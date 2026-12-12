# ruff: noqa: E501
"""E2E: a diagram in an answer, on the component's own harness (the real script, no server, no agent)."""

from __future__ import annotations

from pathlib import Path

import pytest

from streamlit_coco.testing import harness

pytestmark = pytest.mark.e2e

WAIT = 30_000
DARK = {"surface": "#14161B", "text": "#E8E8E6", "muted": "#A0A0A0", "border": "#2A2D34"}


def frame_of(page):
    """The window sits in the harness's iframe."""
    return page.frame_locator("iframe").first


def _open(page, tmp_path: Path, names: list[str], **kw):
    out = tmp_path / "harness.html"
    out.write_text(harness.page(names, 460, 780, 14.4, **kw), encoding="utf-8")
    requests: list[str] = []
    page.on("request", lambda r: requests.append(r.url))
    errors: list[str] = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(out.as_uri())
    page.wait_for_function("window.__cocoReady === true", timeout=WAIT)
    return requests, errors


def _luminance(css_colour: str) -> float:
    r, g, b = (float(v) for v in css_colour.replace("rgb(", "").replace(")", "").split(",")[:3])
    return (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255


def test_a_finished_block_is_drawn_and_no_request_leaves_the_browser(page, tmp_path) -> None:
    requests, errors = _open(page, tmp_path, ["diagram"])
    frame_of(page).locator(".ag-dgv svg").wait_for(timeout=WAIT)
    assert frame_of(page).locator(".ag-dgv svg").count() == 1
    assert "Load table" in frame_of(page).locator(".ag-dgv").inner_text()
    assert [u for u in requests if not u.startswith(("file:", "data:", "blob:", "about:"))] == []
    assert errors == []


def test_the_switch_shows_the_code_and_copy_copies_the_source(page, tmp_path) -> None:
    _open(page, tmp_path, ["diagram"])
    frame_of(page).locator(".ag-dgv svg").wait_for(timeout=WAIT)
    frame = frame_of(page)
    page.frames[1].evaluate(
        "window.__copied = []; navigator.clipboard.writeText = (t) => { window.__copied.push(t); return Promise.resolve(); }"
    )
    frame.get_by_role("button", name="Code", exact=True).click()
    assert frame.locator(".ag-dg pre").inner_text().startswith("flowchart LR")
    assert frame.locator(".ag-dgv").count() == 0
    frame.get_by_role("button", name="Copy diagram code").click()
    page.frames[1].wait_for_function(
        "window.__copied.some((t) => t && t.includes('T -->|valid| L[Load table]'))", timeout=WAIT
    )
    frame.get_by_role("button", name="Diagram", exact=True).click()
    assert frame.locator(".ag-dgv svg").count() == 1


def test_a_diagram_still_being_written_stays_code(page, tmp_path) -> None:
    _open(page, tmp_path, ["diagram_streaming"])
    page.wait_for_timeout(1500)
    assert frame_of(page).locator(".ag-dg").count() == 0
    assert frame_of(page).locator(".md pre").first.inner_text().startswith("flowchart LR")


def test_a_diagram_with_an_error_shows_the_code_and_the_error(page, tmp_path) -> None:
    _open(page, tmp_path, ["diagram_bad"])
    frame_of(page).locator(".ag-dgn").wait_for(timeout=WAIT)
    assert "could not be drawn" in frame_of(page).locator(".ag-dgn").inner_text()
    assert "A --> --> B[" in frame_of(page).locator(".ag-dg pre").inner_text()
    assert frame_of(page).locator(".ag-dgv").count() == 0


def test_a_diagram_and_a_code_block_each_keep_their_own_frame(page, tmp_path) -> None:
    _open(page, tmp_path, ["diagram_with_code"])
    frame_of(page).locator(".ag-dgv svg").wait_for(timeout=WAIT)
    assert frame_of(page).get_by_role("button", name="Copy code").count() == 1
    assert frame_of(page).get_by_role("button", name="Copy diagram code").count() == 1


def test_the_switch_off_leaves_the_block_a_code_block(page, tmp_path) -> None:
    _open(page, tmp_path, ["diagram"], features={"diagrams": False})
    page.wait_for_timeout(1500)
    assert frame_of(page).locator(".ag-dg").count() == 0
    assert frame_of(page).get_by_role("button", name="Copy code").count() == 1


def test_the_diagram_follows_the_window_light_or_dark(page, tmp_path) -> None:
    _open(page, tmp_path, ["diagram"])
    frame_of(page).locator(".ag-dgv svg").wait_for(timeout=WAIT)
    light = (
        frame_of(page)
        .locator(".ag-dgv .node rect, .ag-dgv .node path")
        .first.evaluate("e => getComputedStyle(e).fill")
    )
    assert _luminance(light) > 0.8
    page.goto("about:blank")
    _open(page, tmp_path, ["diagram"], theme=DARK)
    frame_of(page).locator(".ag-dgv svg").wait_for(timeout=WAIT)
    dark = (
        frame_of(page)
        .locator(".ag-dgv .node rect, .ag-dgv .node path")
        .first.evaluate("e => getComputedStyle(e).fill")
    )
    assert _luminance(dark) < 0.3
