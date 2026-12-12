"""Ask CoCo, diagrams: a finished ```mermaid block becomes a placeholder that keeps its source (renderer under node),
the switch, and what ships in the package. The drawing itself is tested in a browser (tests/e2e/test_diagrams.py)."""
# ruff: noqa: E501

import json
import shutil
import subprocess
import unittest
from pathlib import Path

from streamlit_coco import assets, labels, window
from streamlit_coco.features import Features
from streamlit_coco.testing import fixtures as fx

STATIC = Path(__file__).resolve().parents[1] / "streamlit_coco" / "static" / "coco"
MERMAID = "flowchart LR\n  A[Files] --> B[(Stage)]"


@unittest.skipUnless(shutil.which("node"), "node is not installed")
class RendererTest(unittest.TestCase):
    def render(self, text: str, option: str = "undefined") -> str:
        script = (
            f"import {{renderMarkdown}} from {json.dumps((STATIC / 'coco.js').as_uri())};"
            f"console.log(JSON.stringify(renderMarkdown(process.argv[1], {option})));"
        )
        done = subprocess.run(
            ["node", "--input-type=module", "-e", script, text],
            capture_output=True,
            encoding="utf-8",
            check=True,
            timeout=60,
        )
        return json.loads(done.stdout)

    def test_a_finished_block_is_a_placeholder_that_keeps_the_source(self) -> None:
        html = self.render(f"Before\n\n```mermaid\n{MERMAID}\n```\n\nAfter")
        self.assertIn(
            '<div class="ag-code ag-dg"><pre><code>flowchart LR\n  A[Files] --&gt; B[(Stage)]</code></pre></div>',
            html,
        )
        self.assertIn("<p>Before</p>", html)
        self.assertIn("<p>After</p>", html)

    def test_the_language_is_read_in_any_case_and_with_a_space(self) -> None:
        for fence in ("```Mermaid", "``` mermaid", "  ```MERMAID"):
            with self.subTest(fence):
                self.assertIn("ag-dg", self.render(f"{fence}\nflowchart LR\n```"))

    def test_a_block_still_being_written_stays_code(self) -> None:
        for text in (f"```mermaid\n{MERMAID}", f"```mermaid\n{MERMAID}\n``", "```mermaid"):
            with self.subTest(text):
                html = self.render(text)
                self.assertNotIn("ag-dg", html)
                self.assertIn("<pre><code>", html)

    def test_live_text_stays_code_even_when_the_block_is_closed(self) -> None:
        html = self.render(f"```mermaid\n{MERMAID}\n```\n\nand then", "{ live: true }")
        self.assertNotIn("ag-dg", html)
        self.assertIn("<pre><code>flowchart LR", html)

    def test_another_language_is_not_a_diagram(self) -> None:
        for lang in ("sql", "", "mermaid-js", "mermaidx", "python"):
            with self.subTest(lang):
                self.assertNotIn("ag-dg", self.render(f"```{lang}\nx\n```"))

    def test_the_source_is_escaped_never_markup(self) -> None:
        html = self.render(
            '```mermaid\nflowchart LR\n  A["<img src=x onerror=alert(1)>"] --> B\n```'
        )
        self.assertNotIn("<img", html)
        self.assertIn("&lt;img src=x onerror=alert(1)&gt;", html)

    def test_two_blocks_are_two_placeholders(self) -> None:
        self.assertEqual(
            self.render(
                f'```mermaid\n{MERMAID}\n```\n\ntext\n\n```mermaid\npie\n  "a": 1\n```'
            ).count("ag-dg"),
            2,
        )


class PackageTest(unittest.TestCase):
    def test_the_switch_is_on_by_default_and_reaches_the_window(self) -> None:
        self.assertTrue(Features().diagrams)
        self.assertFalse(Features(diagrams=False).diagrams)
        self.assertTrue(Features.all().diagrams)
        self.assertIn('"diagrams": f.diagrams', Path(window.__file__).read_text(encoding="utf-8"))

    def test_mermaid_ships_inside_the_script_and_asks_for_nothing_outside(self) -> None:
        with_it, without = assets.js(), assets.js(with_fonts=False)
        self.assertIn("const COCO_MERMAID = ", with_it)
        self.assertNotIn("COCO_MERMAID =", without)
        self.assertIn("const COCO_MERMAID = ", assets.js(with_fonts=False, with_diagrams=True))
        self.assertNotIn("const COCO_MERMAID = ", assets.js(with_diagrams=False))
        self.assertIn("diagrams", assets.GROUPS)
        # no script is loaded from a website: Mermaid is run from the string
        part = (STATIC / "parts" / "diagrams.js").read_text(encoding="utf-8")
        for forbidden in ("http://", "https://", "import(", "createElement('script')", "fetch("):
            self.assertNotIn(forbidden, part)

    def test_mermaid_is_strict_and_its_licence_is_beside_it(self) -> None:
        part = (STATIC / "parts" / "diagrams.js").read_text(encoding="utf-8")
        self.assertIn("securityLevel: 'strict'", part)
        self.assertTrue(
            (STATIC / "vendor" / "mermaid.LICENSE")
            .read_text(encoding="utf-8")
            .startswith("The MIT License")
        )

    def test_its_sentences_are_in_the_table(self) -> None:
        for key in (
            "label",
            "switch",
            "view_diagram",
            "view_code",
            "copy",
            "drawing",
            "failed",
            "unavailable",
        ):
            self.assertIn(f"window.diagram.{key}", labels.DEFAULT)

    def test_the_fixtures_are_valid_views(self) -> None:
        for name in (
            "diagram",
            "diagram_streaming",
            "diagram_bad",
            "diagram_with_code",
        ):
            self.assertEqual(json.loads(json.dumps(fx.VIEWS[name])), fx.VIEWS[name])


if __name__ == "__main__":
    unittest.main()
