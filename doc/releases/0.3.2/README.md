# Release kit — 0.3.2

Patch cut: **diagrams in the window.** A finished ` ```mermaid ` block in an answer is drawn as a diagram, with a Diagram / Code switch and a Copy that copies the source; it follows the window's light or dark look. Mermaid (MIT) ships inside the package and runs in the browser only, so it works offline and in Streamlit in Snowflake. `Features(diagrams=True)` (the default) switches it. The package grows by about 3.5 MB. Also: the dev lock moves `filelock` to 4.3.3 (Dependabot, dev-only). No new screenshots yet: add one of a diagram before the outreach.

Tag date: 2026-12-12 (planned; see the checklist for what actually happened).

| File | Purpose |
| --- | --- |
| [CHECKLIST.md](CHECKLIST.md) | Master pre-release gate |
| [NOTES.md](NOTES.md) | Themes / learnings |

Outreach (dev-only): [`../../../doc-dev/releases/0.3.2/`](../../../doc-dev/releases/0.3.2/).

Feature: [`../../features/ask-coco/ask-coco.md`](../../features/ask-coco/ask-coco.md) (the diagrams section).

Mechanics: [`../../deployment/publish.md`](../../deployment/publish.md) · QA: [`../../testing.md`](../../testing.md).
