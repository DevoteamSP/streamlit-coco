# Release checklist — 0.3.2

**Owner:** streamlit-coco maintainers
**Tag date:** 2026-12-12 (planned; re-date if it slips)
**GitHub Release / PyPI:** see *Published URLs* below (filled in after the tag)

Patch cut of [`0.3.1`](../0.3.1/CHECKLIST.md): diagrams in the window. Outreach drafts: [`../../../doc-dev/releases/0.3.2/`](../../../doc-dev/releases/0.3.2/) (dev-only).

---

## 1. Product docs

- [x] **`pyproject.toml`**: `version = "0.3.2"` (and `streamlit_coco.__version__`, `uv.lock`, `examples/app_builder/uv.lock`)
- [x] **`CHANGELOG.md`**: `[Unreleased]` to `## [0.3.2] — 2026-12-12`; fresh `[Unreleased]` at top
- [x] **`doc/roadmap.md`**, **`doc/prd.md`**, **`README.md`**, **`doc/releases/README.md`**, **`doc/api.md`**: version and status
- [x] Feature: [`features/ask-coco/ask-coco.md`](../../features/ask-coco/ask-coco.md) (diagrams); live row 37 in [`test-checklist.md`](../../features/ask-coco/test-checklist.md)
- [x] Public kit `doc/releases/0.3.2/`; outreach kit `doc-dev/releases/0.3.2/` (drafts only)
- [ ] Screenshot of a diagram in `screenshots/` (for the outreach)

## 2. Quality gates

- [x] the full gate, 2026-12-08: lint clean; 810 passed and 1 skipped; 27 browser tests; `pip-audit` and `audit_locks` clean after `filelock` 4.2.4 to 4.3.3 (dev lock, Dependabot alert on `uv.lock`; override floor now `>=4.3.0`)
- [x] **Compatibility with released versions**: `tests/fixtures/api_0.3.2.json` and `tests/test_compat_032.py` (the difference from 0.3.1 is `Features.diagrams`); 812 passed after it
- [ ] `uv run --extra dev python scripts/release_check.py`
- [x] Wheel and sdist built (`uv build`), Mermaid inside. [ ] installed in a clean environment
- [ ] **Live row 37** of the ask-coco checklist on a real Cortex Code: not run

## 3. GitHub + PyPI

Follow [`doc/deployment/publish.md`](../../deployment/publish.md).

- [x] On `-dev` `main` (`ff6ffa6`, `cf3e287`; not yet pushed to the dev remote)
- [x] Public sync to `lletourmy/streamlit-coco` (`719c528` "Release 0.3.2"); CI and Security green
- [x] Tag `v0.3.2` (annotated); the Release workflow succeeds
- [x] GitHub Release has the wheel, the sdist and the SBOM; PyPI lists 0.3.2
- [x] Mirrored on `DevoteamSP/streamlit-coco` (2026-12-12, `0d9f0bc`, tag `v0.3.2`; CI, Security and Release green; no PyPI upload, still two files)

## 4. Outreach (optional for a patch)

- [x] LinkedIn / community drafts in `doc-dev/releases/0.3.2/` (not posted)

### Published URLs

| Channel | URL | Date |
| --- | --- | --- |
| GitHub Release | https://github.com/lletourmy/streamlit-coco/releases/tag/v0.3.2 | 2026-12-12 |
| PyPI | https://pypi.org/project/streamlit-coco/0.3.2/ | 2026-12-12 |
| GitHub Release (DevoteamSP mirror) | https://github.com/DevoteamSP/streamlit-coco/releases/tag/v0.3.2 | 2026-12-12 |
| LinkedIn | | |

## 5. Sign-off

| Role | Name | Date |
| --- | --- | --- |
| Engineering | | |
| Docs / product | | |
