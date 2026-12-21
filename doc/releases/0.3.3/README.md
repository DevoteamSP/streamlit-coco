# Release kit — 0.3.3

Patch cut: **the window opens docked.** `ask_coco(open_at="left" | "right" | "full" | "float")` opens the window at once, in that place, when the browser session starts; the user can still move or minimise it. A place switched off by `Features(dock=False)` or `Features(full_page=False)` opens floating. Default `None`: the launcher, as before. Also: the dev lock moves `snowflake-connector-python` to 4.8.1 (GHSA-wfjf-896m-7r59, dev-only).

Tag date: 2026-12-21.

| File | Purpose |
| --- | --- |
| [CHECKLIST.md](CHECKLIST.md) | Master pre-release gate |
| [NOTES.md](NOTES.md) | Themes / learnings |

Outreach (dev-only): [`../../../doc-dev/releases/0.3.3/`](../../../doc-dev/releases/0.3.3/).

Feature: [`../../features/ask-coco/ask-coco.md`](../../features/ask-coco/ask-coco.md) (the window's places).

Mechanics: [`../../deployment/publish.md`](../../deployment/publish.md) · QA: [`../../testing.md`](../../testing.md).
