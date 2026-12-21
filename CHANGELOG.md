# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).
Pre-PyPI history used date headings (`YYYY-MM-DD`). From `0.1.0` onward, use semver
(`## [X.Y.Z] — YYYY-MM-DD`). Package version lives in `pyproject.toml`.

Living plan (what’s next): [`doc/roadmap.md`](doc/roadmap.md).

---

## [Unreleased]

## [0.3.3] — 2026-12-21

The window can open docked. Upgrading from 0.3.2: nothing to change; `open_at` is opt-in.

### Added

- **`ask_coco(open_at=)`.** `"left"`, `"right"`, `"full"` or `"float"` opens the window at once, in that place, when the browser session starts; the user can still move or minimise it. A place switched off by `Features(dock=False)` or `Features(full_page=False)` opens floating. Default `None`: the launcher, as before.

### Security

- Development lock: `snowflake-connector-python` 4.8.1 (GHSA-wfjf-896m-7r59, `write_pandas` SQL injection with identifier quoting off).

## [0.3.2] — 2026-12-12

Diagrams in the window. Upgrading from 0.3.1: nothing to change; `Features(diagrams=True)` is the default, so a finished `mermaid` block is drawn; set it to `False` to keep it a code block. The package grows by about 3.5 MB.

### Added

- **Diagrams in the window.** A finished ` ```mermaid ` block in an answer is drawn as a diagram, with a Diagram / Code switch and a Copy that copies the source; it follows the window's light or dark look. A block CoCo is still writing stays code, so a half-written diagram is never drawn; a diagram Mermaid cannot read shows its code and the error. Mermaid (MIT) ships inside the package, uses its strict security level and runs in the browser only when the first diagram appears: no request leaves it, so it works offline and in Streamlit in Snowflake. `Features(diagrams=True)` (the default) switches it; off, the block is a code block. The package grows by about 3.5 MB.

## [0.3.1] — 2026-11-20

A settings file of its own for the window's Cortex Code, and fixes to what the window shows and what the policy asks. Upgrading from 0.3.0: nothing to change; the new option is opt-in and an application that does not set it behaves as before.

### Added

- The window can start Cortex Code with a settings file of its own (`CocoOptions.settings_file`, passed to the program as `cortex --config`), so the user's own plugins, hooks and environment do not reach the application's sessions. It replaces the user's `~/.snowflake/cortex/settings.json` for those sessions (what is not in the file is not read); a file that does not exist fails the connection with a sentence and starts nothing; the managed agent does not use it. Headless sessions get it too (`to_sdk_options()` merges it into `extra_args`, the settings file winning for `config`). Nothing changes for an application that does not set it. Needs a Cortex Code with `--config` (1.2.45 has it).

### Changed

- **No Makefile.** Every `make` target is now a `uv` command, listed in [`AGENTS.md`](AGENTS.md), the README and [`doc/testing.md`](doc/testing.md) (`uv sync --extra dev`, `uv run --extra dev ruff check .`, `uv run --extra dev python -m pytest tests/ --ignore=tests/e2e --ignore=tests/e2e_classic`, `uv run --extra e2e python -m pytest tests/e2e tests/e2e_classic -m e2e`, `uv run --extra dev python -m streamlit run examples/chat_app.py`, ...). The examples that have a folder of their own run with `uv run --directory examples/<name> --project ../..`. The package, its API and CI are unchanged. The `native-shop-*` targets are the `snow` commands of `examples/skills_hub_native/DEPLOY.md`.
- **The consultant training pack (`doc/training/`) is removed**: the enablement guides, the quiz app and their translations. Workshop W01 now points to the README, the local setup guide and the demo script.
- In the full-page window the conversation uses the whole width of the window (two rem in from each edge) instead of a 52 rem column in the middle. The confirmation and panel boxes keep their width.

### Fixed

- A turn's `result` event carries the `usage` the CLI reports (input, output and cache tokens), so an application that counts tokens can read them. It was dropped on the way. An event with no usage looks as before.
- Markdown that CoCo writes before a call (a heading, a table, a list, code, two paragraphs) shows as a message of its own. It was the title of the call's group, with its lines joined: before a question card, a table showed as one flat line of raw Markdown. A one-line sentence is still the group's title.
- Bold text that holds code (`**`stage`:**`) shows in bold, without its stars. The code inside it cut the stars apart.
- Edits that Cortex Code sends together in one *direct tool calling* call are judged one by one, like the same edits sent alone. A batch of reads and file changes asks once, lists every change, and the tick *Do not ask again for changes in this folder* covers it. Before, the tick never covered a batch, so it asked again each time.
- The last message of a turn no longer shows twice after a question or a plan. The final result repeats all the text of the run, and the part said before the question was already in an earlier turn.

### Security

- The development lock moves `msgpack` from 1.2.1 to 1.2.4 (CVE-2026-114613). It is a transitive dependency of `pip-audit` (a dev tool), not of the wheel: nothing changes for an installed package.

## [0.3.0] — 2026-10-26

Snowflake's managed coding agent runs in the same window, with no `cortex` program, and every decision can be written to an audit log. The SDK is now `snowflake-cortex-agent-sdk` for both. Upgrading from 0.2.x: nothing to change for an application that uses the Cortex Code program (`pip install streamlit-coco[sdk]` installs the new package; replace a pinned `cortex-code-agent-sdk` in your own requirements). Everything new is opt-in, and every new parameter is keyword-only with a default that keeps today's behaviour. The managed agent and the Native App example are experimental (the SDK is a public preview, `0.0.x`).

### Added

- **Approval audit log:** `AuditLog(path, who=...)` and `ask_coco(audit=)` write one JSON line per call that asked the user, was covered by a standing permission or was refused: who, when, the agent, the tool, the decision (`allowed`, `declined`, `expired`, `refused`, `standing`, `revoked`) and the exact command, SQL or path the user was shown. Works with every agent. Off by default; the file is readable by its owner only; a failing write is logged and never stops CoCo (SEC-01 of the threat model). Credentials in what the user was shown are redacted before the write (`redact_secrets`, overridable with `AuditLog(redact=)`, `None` to write as shown; what it does not protect is documented), and an allowed call gets a second `outcome` line (`succeeded`, `failed`, `not_run`, `no_result`) joined by `tool_id`.
- **Files attached in the managed window:** `ManagedOptions(upload_stage="DB.SCHEMA.STAGE", connection=...)` puts each attached file in a folder of this conversation on a stage mounted at `/uploads` in the sandbox; the agent is told the sandbox path (never the local one), no copy stays in the working folder, and the folder is removed from the stage when the conversation ends. Files go in **before the first message**: the sandbox reads the stage once (checked live), so a later one is refused with a sentence that says to start a new conversation. Without `upload_stage` an attached file is refused and the window says why. An agent opts in with an optional `carry(paths)` (`backend.py`).
- `check_environment(managed=True)` and `require_environment(managed=True)`: the managed agent runs in Snowflake, so the `cortex` program is not looked for and `ready` needs only the SDK. `CocoEnvironment.managed`.
- `FolderPolicy(where=)` and `SANDBOX_WHERE`: the request's "Where" line names the Snowflake sandbox, not a local folder the managed agent does not have. An agent can bring its own window words (`labels`); the managed agent's first screen says it works in a sandbox and no longer says it reads project files.
- Least-privilege role documentation (SEC-02, `doc/security/threat-model.md` section 8) and the threat model for the managed agent and the Native App.
- Tests: `tests/test_audit.py`, `tests/test_managed_files.py`, the probe tests, and `tests/e2e/test_managed_window.py` on `examples/e2e_managed_harness.py` (the window on the managed agent over a scripted stream of Snowflake's client: first screen, a command that asks in the sandbox, Allow, Decline, the audit lines, an attached file).
- **Managed agent (experimental):** `ManagedOptions` and `managed_agent` run Snowflake's managed coding agent (Cortex Agent SDK) in the same window, with no `cortex` program: `ask_coco(".", agent=st_coco.managed_agent(ManagedOptions(account=..., token=...)))`. Every approval still goes through the policy and the gate; the run is always created with `permission_policy="always_ask"` and only the user's Allow is sent, as the server's one-call "Allow this command" (never its "Allow all ... for this session"). The server asks only about calls it rates risky; the policy sees those. `options_from_connection(profile, role=...)` builds the options from a `~/.snowflake` profile (session token, least-privilege role) and `SANDBOX_WORDS` tells the request that a command runs in the Snowflake sandbox; `make managed` runs `examples/managed_chat.py`. `streamlit_coco.backend.AgentBackend` names the surface an agent keeps (the Cortex Code agent, the managed agent and the scripted agent). Tested on a scripted stream (`testing/managed_fake.py`) and run live on a Snowflake account (a read-free answer, a declined and an allowed write, with a session token and the `PUBLIC` role).

- **Skills shop example (experimental):** `make skills-hub` runs `examples/skills_hub/`: skills (a `SKILL.md` folder) kept on a Snowflake stage, a shop to browse them and a chat with one chosen skill on the managed agent (`stage_skills`); `make publish-skill` validates and publishes a skill folder (versions never change). Before a chat the app checks that the folder on the stage is the one that was published, an added file included. Run live on a scratch stage. See [`examples/skills_hub/README.md`](examples/skills_hub/README.md).

- **Skills shop as a Native App (experimental):** `examples/skills_hub_native/` packages the shop and the one-skill chat as a Snowflake Native App that runs as a Snowpark Container Services service (`make native-shop-image`, `make native-shop-deploy`, see its `DEPLOY.md`). The service logs in with its own token, publishes the skills baked into the image to the application's stage when it starts (a version already there is never replaced; the stage is in a schema that is not versioned, so skills survive upgrades) and the managed agent runs as the application. Needs two grants to the application for Cortex, in `scripts/grant_privileges.sql`, that you run yourself. Run live on a Snowflake account: the Agent API answered a skill from inside the service. `examples/skills_hub_native/COCO_PROMPT.md` is a prompt for Cortex Code that asks a new user for the parameters (profile, role, warehouse, image repository), checks the account and builds, installs and starts the application, asking before every step that creates, costs credits or grants a right.

- `make release-check` (`scripts/release_check.py`): before a release, the version is free on PyPI and the public tags, the public CHANGELOG has no release this one lacks, every lock is audited, open Dependabot alerts are listed by manifest, and the sync dry run is summarised (deletions, generated `out/` files, dev-only leaks). `make audit` now also audits every `examples/*/uv.lock` (`scripts/audit_locks.py`), which the root audit could not see.

### Changed

- There is no `mode="api"` on `CocoOptions`: the Cortex Agent SDK has one local interface (`mode` is `cli` only) and the managed agent is a separate backend (`managed_agent`, `AgentBackend`), so one library covers both with the same window, policy and gate. The development lock holds `snowflake-cortex-agent-sdk` 0.0.3 (a public preview: pin and re-check before a release).
- The managed agent no longer reuses the Cortex Code prompt: it has its own instructions (it runs in Snowflake's sandbox, with no question or plan tool) and is told nothing of this computer. Found live: it had answered with the developer's local working folder.
- The `sdk` and `dev` extras now install `snowflake-cortex-agent-sdk>=0.0.3,<0.1` (a public preview, so capped below `0.1`; the Cortex Agent SDK, `cortex_agent_sdk.cortexcode`) in place of `cortex-code-agent-sdk`. It drives the same local `cortex` program with the same options, messages, `can_use_tool` and hooks; nothing changes for an application (`pip install streamlit-coco[sdk]` stays). The window, the approval gate and `query()` were run against a live Cortex Code 1.2.18. The environment probe and the "SDK missing" messages name the new package. Replace a pinned `cortex-code-agent-sdk` in your own requirements.

### Security

- The development locks (`uv.lock`, `examples/app_builder/uv.lock`) cover Python 3.11 and later (`[tool.uv] environments`). A Python 3.10 branch kept `pillow` 12.3.0 in them (Pillow 13, which fixes its advisories, needs 3.11), and Dependabot reports every version in a lock. The package still declares `requires-python >=3.10` and does not pin Pillow; only `uv sync` and `uv lock` in this repository need Python 3.11. CI and the release workflow already run on 3.11.

### Fixed

- The line that says what a standing permission covers ("CoCo no longer asks before it ...") ended with two full stops.
- The public CI failed on a fresh `uv sync` (the public tree has no `uv.lock`): with `[tool.uv] environments`, uv 0.13 also resolves for Pyodide (emscripten), where `playwright` has no wheel. The environments now leave emscripten out (both `pyproject.toml` files; locks relocked, no package version changed). Gitleaks flagged the fake credentials the audit and skills-shop tests use on purpose: `.gitleaks.toml` allowlists those two test files and keeps the default rules.

## [0.2.2] — 2026-10-25

Ask CoCo can leave the corner: attached to an edge on the full height of the page, or on the whole page. The page can be told where the window is, and take the rest of the screen. Upgrading from 0.2.0 or 0.2.1: nothing to change; every new parameter is keyword-only with a default that keeps today's behaviour.

### Added

- Three icons in the window's title bar: attach to the left edge, attach to the right edge (full height, `min(30rem, 100vw)` wide), or fill the page. The pressed icon puts the window back. `Features(dock=False)` and `Features(full_page=False)` remove them (both on by default). Each icon shows a hint after 750 ms.
- A click on the title bar (not on one of its buttons) minimises the window.
- `ask_coco(on_layout=fn)`: `fn(place)` is called when the window changes place (`closed`, `float`, `left`, `right`, `full`), then the page reruns once. `get_window(key).place` reads it on any run; the browser also writes `data-coco-place` and `--coco-dock-w` on `<html>` for the page's own CSS.
- `ask_coco(split=True)`: while the window is attached to an edge, the page takes the rest of the screen instead of being covered.
- Docked and full-page windows sit above the page's header, menu bar and sidebar; the floating window no longer reaches up under them on a short screen.
- Tests: `tests/e2e/test_window_layout.py` (the places, the switches, the callback and split, the hint, the title bar over the header).

### Changed

- `examples/app_builder` and `examples/bi_to_semantic`: Ask CoCo is the only agent surface, on every screen. The sidebar Off/On switch and the Copilot rail are gone; Build, Fix with CoCo and the BI jobs are sent to the window. App Builder suggests its own questions on each screen, BI → Semantic too. Both use `split=True`.
- `examples/modern_chat` starts with Ask CoCo (then Rail, then Both) and has a Split screen selector in the sidebar.

### Security

- Development lock: `pip-audit` found 41 advisories in `pillow`, `filelock` and `certifi`. Locked `streamlit` 1.66.1 (it capped `pillow<13`), `pillow` 13.0.0, `certifi` 2026.10.23 and `filelock` 4.2.4 (a `[tool.uv]` override on Python 3.11+, because the Snowflake connector still says `filelock<4`). The package floor is still Streamlit 1.55; the browser tests pass on 1.66.1.

### Fixed

- The Ask CoCo window no longer blinks, and the page's own layers no longer show on top of it, while it waits for an answer. Each poll reruns the window's fragment; when a run was slow, Streamlit faded the stale component (opacity below 1), which made it a stacking context for the fixed window. The host container now keeps opacity 1.

## [0.2.1] — 2026-10-20

The README names the asset contributor. No code change: `0.2.1` is `0.2.0` with the README that PyPI shows (a published file cannot be changed).

### Changed

- README ownership table: Alentz Joseph (Devoteam) is listed as asset contributor, in place of the generic contributors row.

## [0.2.0] — 2026-10-20

Ask CoCo, a floating window, beside the 0.1.9 chat family. `chat`, `panel`, and `copilot_rail` stay the default.
Upgrading from 0.1.9: nothing to change. Every name, parameter and default of 0.1.9 is kept (a test holds the package to it). The one new requirement is Streamlit 1.55 or later.
Migration sheet: [`doc/features/ask-coco/ask-coco.md`](doc/features/ask-coco/ask-coco.md).

### Added

- [Ask CoCo design canvas](doc/features/ask-coco/design/README.md): 86 frames, two host-page views, the original manifest and styles, and finished standalone browser consultation pages, with no build step, and a styled index using the canvas palette and local Montserrat.
- `ask_coco(cwd, ...)` mounts the launcher and the window; `get_window(key)` returns its handle (`ask`, `result`, `form`, `open`, `notice`, `latest_answer`, `new`, `disconnect`, `conversation`).
- `Features` and `Attachments` (comfort, planning, display switches, session details, files attached in the field), `Gate`, and the `policy` module (`FolderPolicy`, `Command`, `git_readonly`, `request`, ...) as `st_coco.policy.X`. The default policy is the safest: reading inside the working folder is free, everything else asks.
- `streamlit_coco.testing` and `STREAMLIT_COCO_AGENT=mock`: run any application on the scripted agent, with no Snowflake login.
- `examples/headless_pipeline.py` answers approvals in code through a `Conversation` with a policy.
- 0.1.9 compatibility guard: `tests/test_compat_019.py` holds the public API (names, modules, class members, parameter names, order and defaults) to a snapshot of 0.1.9, `tests/fixtures/api_0.1.9.json`. The 0.1.9 tests of the chat family are kept (`test_copilot_rail.py`, `test_rich_text.py`, `test_classic_core.py`, `test_classic_smoke.py`, `tests/e2e_classic/`).
- `make modern-chat` (`examples/modern_chat`): Rail, Window, or Both. Both shows the Copilot column and Ask CoCo together.

### Changed

- The floating window is off until you pass `mini=True` to `chat`, `panel`, or `copilot_rail`, or call `ask_coco(cwd)`. On the rail, `copilot_rail(..., ask=True)` adds **Minimize** (off by default, so a 0.1.9 rail draws no new control): it hides the rail and opens the window; **Restore** closes the window and brings the rail back. `mini=True` returns the window handle. Session tool allow-lists are not copied onto the window; its rights are its policy. When the rail is already connected, the window starts with that same Snowflake profile. The two clients stay separate.
- The demo apps (`make simple-chat`, `approval`, `structured`, `cwd-upload`, `backlog`, `bi-semantic`, `app-builder`) keep the 0.1.9 chat, panel, or rail. Each has an **Ask CoCo** control in the sidebar, Off by default. On keeps the window minimized until **Minimize**. `make chat` still runs the simple demo.
- `render_output_field` accepts a `CocoSession` (the 0.1.9 field) or a window handle (text only, self-refreshing), in the same first parameter, `session`, as in 0.1.9.
- Streamlit 1.55 or later is required (it was 1.53). `copilot_rail` has called `st.popover(key=)`, new in 1.55, since `0.1.8`: on 1.53 and 1.54 it raised a `TypeError`. pip upgrades Streamlit when it installs this version.
- `make e2e` drives the window on the scripted agent and uses the installed Edge when Playwright's Chromium is not installed. It also runs the 0.1.9 browser tests of the chat helpers (`tests/e2e_classic`).

### Fixed

- Path-policy regression tests respect native Windows and POSIX path semantics while checking that ambiguous paths never become free reads.
- A search request names the same kind of place on every machine: the folder walk that finds the first file a read would ask for now goes in name order, not in the filesystem's listing order (a Linux runner could say "a memo" where macOS said "a draft").

### Security

- Lockfiles: `gitpython` 3.1.61 → 3.2.1, `mcp` 1.28.1 → 1.30.0 (kept on 1.x: the fix is in 1.30.0, and the Snowflake SDKs expect `mcp<2`), `pyjwt` 2.13.0 → 2.15.1, `snowflake-connector-python` 4.7.1 → 4.8.0 and `urllib3` 2.7.0 → 2.8.0, in `uv.lock` and `examples/app_builder/uv.lock`. Every locked version is outside the vulnerable range of the 23 open Dependabot alerts, and `make audit` is clean. The alerts close once this reaches `main`.

## [0.1.9] — 2026-09-10

Copilot rail can pick which Snowflake connections TOML to use.

### Added

- Copilot rail **Config file** + **Connection** selectboxes on one row — the connection popover lists `~/.snowflake/*.toml`. A single file is still listed (one option). `toml_file=` sets the default. Profile names come from the selected file. Helpers: `list_snowflake_connections()`, `list_snowflake_toml_files()`, `resolve_snowflake_config_path()`.

## [0.1.8.1] — 2026-09-07

Copilot rail starters can fill the chat input without sending.

### Added

- Copilot rail **deferred example questions** — `copilot_rail(..., deferred=True)` copies the question into the chat input on click instead of sending it. Per-item override: `{"title", "question", "deferred": True}` (or a `(title, question, deferred)` triple). Starters stay visible until a turn is actually sent.

### Changed

- BI → Semantic (`make bi-semantic`) passes `deferred=True` so starter clicks fill the input for edit-then-send. App Builder still sends on click.

## [0.1.8] — 2026-09-06

App Builder for business users, plus rail starter questions and Display config.

### Added

- Copilot rail **example questions** — `copilot_rail(example_questions=…)` shows starter buttons after Connect on an empty transcript. Each item is `{title, question}`: the title is the button label, hover shows the question, click sends that text to CoCo. They hide once a user/assistant turn or a queued job is present (and come back after **Clear chat**). App Builder and BI → Semantic pass a short set.
- **App Builder** example (`examples/app_builder`, `make app-builder`) — type library with **topic pills**, local types that need **no Snowflake** (CSV explorer, call transcription, meeting recap, prompt library), filled brief, demo scaffold or CoCo Write, Preview via `app_viewer()`.
- App Builder **profile step** — dropping the KPI presentation demo fixture runs a deterministic pandas profile (`engine/profile.py`, no CoCo) and pre-fills metrics / grain / filters as findings to confirm. Audience and must-not stay blank (only a person can answer them). Library cards and the Brief chrome show a **grounding** pill (Files / Semantic view / Documents / URLs).
- App Builder chrome — pages **Welcome · Library · Brief · Studio · Admin**, **Open Copilot** / **Open Preview** labels, a rewritten Welcome, a three-step Brief (your data · what we found · only you can answer), and an **Admin** screen (type cards on the left, editor on the right) to view / add / edit / delete app types.
- App Builder **KPI guidelines** — `types/semantic-kpis/` ships `SKILL.md` + `reference/streamlit_app.py` + `CHECKLIST.md`. After an approved Write, Preview auto-runs; the generate prompt self-checks once against the checklist / `.preview.log`, then stops (manual **Fix with CoCo** if still red).
- App Builder Copilot — **App brief** expander on the rail to edit the owner brief **and every type question**, with **Save** and **Save & regenerate** (queues CoCo to rewrite the app from `BRIEF.md`).
- App Builder **shared generation skill** (`types/shared/SKILL.md`) — every Build / regenerate prompt tells CoCo to Read this file plus the type `SKILL.md` (absolute paths; both folders mounted via `add_dirs`). Admin can edit both files. Type skills extend shared; they do not replace it.

### Changed

- App Builder Welcome — only **Get started — browse types** remains; **Try a demo type** and the Welcome **Open Copilot** button are gone (Copilot stays in the header).
- App Builder skills live under `types/` — each type’s `SKILL.md` sits next to `type.json`; the shared pack is `types/shared/SKILL.md` (no `type.json`, so it is not a catalog card).
- Copilot rail **Display config** — the **Last messages** / **First 200 characters** pills move into an icon-only Material popover (`:material/display_settings:`, no label). Inside: the same on/off pills plus sliders for last-message count (1–50) and first-*n* characters (40–1000). Slider and pill changes fragment-rerun the rail (popover stays open) so the transcript updates live. New helper: `transcript_display_config()`. `transcript_view_pills()` stays for apps that call `panel()` directly. While CoCo runs, **Working · …** and the model name sit on one row.
- App Builder generate prompt — self-check against `CHECKLIST.md` only when the type ships one (KPI does; other types skip without commenting).
- App Builder **Brief** — **Build this app**, **Try a local demo**, **Open Copilot**, **Open Studio**, and **Delete app** sit at the top of the page. **App name** is its own card above **Your brief** (display name; folder slug stays). No expanders; type story / allows / will-not in columns; sketches under the brief; one **Questions** card on the right. Profile metrics appear only when a file was read.
- App Builder apps are **named** — Library **Create a new project** (type card popover + App name) writes `out/<slug>/`; header **New app** is gone; Resume and the header badge show the app name. Resume and Brief can **delete** an app (confirm popover).
- App Builder **Library** — **Resume** and **Create a new project** both use a 6-column grid. Topic pills sit at the top and filter saved apps and types. Resume cards show name, type, grounding, last updated, Open / Delete.
- App Builder catalog — each type brief gained two extra questions (audience, tone, layout, comparison, …). **`0.1.8` live set locked** to the six folders under `types/` (KPI presentation, Data quality, Call transcription, Meeting recap, Prompt library, CSV explorer). Document comparison and every `urls` type are later.
- App Builder **Admin** — type cards and the type editor sit in bordered panes with a vertical resize slider; short fields use three-column rows; icon is a Material Symbol popover; Brief questions sit in tabs (add / edit / delete), not a JSON textarea.
- BI demo fixtures live under [`examples/bi_samples/`](examples/bi_samples/) (`tableau/` + `powerbi/`). Chat exploratory prompts stay in [`examples/testdata/`](examples/testdata/).

### Fixed

- App Builder **Save & regenerate** now writes `BRIEF.md` from the expander widgets before queuing CoCo, and does not let the Brief page overwrite that file on the same turn.

### Security

- Lockfile: `gitpython` 3.1.58 → 3.1.61 and `pip` 26.1.2 → 26.2.1 (`make audit`).

## [0.1.7] — 2026-08-15

Alpha follow-up: a reusable Streamlit App Viewer, and BI → Semantic now loads Tableau **or** Power BI.

### Added
- **App viewer** (`app_viewer()`, `start_app_preview` / `stop_app_preview`, `last_preview_exception`, `default_fix_prompt`) — child Streamlit process, iframe, **Fix with CoCo** via `on_fix`. Optional `title_extra=` sits on the title row immediately left of **Close**. The host queues the job; the viewer does not import `copilot_rail`. Feature: [`doc/features/app-viewer/`](doc/features/app-viewer/)
- Power BI parse for the BI → Semantic example: **`pbixray` is the primary** `.pbix` / `.pbit` reader (VertiPaq `DataModel`); `DataModelSchema` is a `.pbit` fallback. Default pack is Microsoft's MIT Obvience samples (`Customer Profitability Sample (auto).pbix` + `Corporate Spend.pbix`). Screen 4 compares colliding table contracts (`Fact` / `Scenario` / `Date`) — public samples have no RLS.

### Changed
- README: **When not to use** and **Ownership** sections; **Architecture** explains `panel()` → session → SDK → CLI (not a file tree)
- **Example: BI → Semantic** — `examples/tableau_to_semantic` is now `examples/bi_to_semantic` (`make bi-semantic`; `make tableau-semantic` still aliases). Load accepts Tableau **or** Power BI. Load puts **Upload** / **Use MIT Tableau** / **Use MIT Power BI** on one row and lists sources as type-icon cards (size, format, modified) with a **Remove** action. A **Welcome** screen explains the app, the six-step flow, and how to use Copilot / Preview. The generated Power BI consumer composes a KPI row, chart cards, and one detail table from report visuals (skips slicers / textboxes / tooltip pages; no longer one dataframe per tile). The CoCo brief is a BI UX spec (page tabs, slicers, cross-filter, Altair, focus mode, distinct theme) instead of a restyle of the Python scaffold. Preview chrome is `st_coco.app_viewer()` (Python consumer on **:8511**, CoCo consumer on **:8512**). **Generate with CoCo** opens the Copilot rail and asks you to connect if the session is not up. Copilot and Preview can open together; **Fix with CoCo** queues `default_fix_prompt` as a job.

### Fixed
- `make audit` / CI `pip-audit` use `--skip-editable` so a pre-tag version bump is not reported as “Dependency not found on PyPI”

## [0.1.6] — 2026-08-13

Alpha follow-up: a reusable Copilot rail, consultant training pack, and a Tableau → Semantic example that uses the rail as a product copilot (not a chat window).

### Added
- **Copilot rail** (`copilot_rail()`, `transcript_view_pills()`) — generic right-rail Copilot (connection, queued jobs, transcript pills: last messages / first 200 characters). `panel()` / `render_transcript()` gain `preview_chars=`. Feature: [`doc/features/ask-coco/ask-coco.md`](doc/features/ask-coco/ask-coco.md)
- **Example: Tableau → Semantic** — multipage demo (`examples/tableau_to_semantic`, `make tableau-semantic`) that extracts estate/KPI/access drift from MIT Tableau Server workbooks, arbitrates with `request_input`, Writes a semantic view + row access policy, and generates a Streamlit consumer (**Build with python** or **Build with CoCo** with **Save Brief** → generate; brief reloads from `BRIEF.md`) with **disconnected** (no warehouse) and live `SEMANTIC_VIEW(...)` modes. **Preview** shares the Copilot right-rail slot (inline studio or run-on-the-fly at `:8511`); the split uses `streamlit_extras.resizable_columns`. Screens 2–5 restore `out/*.json` when the session reopens.
- **Training pack** — consultant enablement under [`doc/training/`](doc/training/) (overview, setup, hands-on lab, demo script, quiz, enablement deck) plus workshop [`W01`](doc/methodology/workshops/w01-setup-architecture-first-app.md)

### Changed
- README: document `make cwd-upload`, `make e2e-install` / `make e2e`, `make test-all`, and `make tableau-semantic`
- **Copilot rail** — transcript pills sit beside Connection (no **Transcript** label / “Showing …” caption); changing them fragment-reruns Copilot only. Long cwd paths in the status caption use `...` in the middle (100-character cap). **Working · thinking…** is a badge on that same row instead of a tall status card. **Cancel job** sits on the title row beside Close and hides when the CoCo turn finishes (`on_job_finished`).

### Fixed
- **Structured output** — strip `$schema` / `$id` before passing JSON Schema to the CoCo SDK (avoids `no schema with key or ref "https://json-schema.org/draft/2020-12/schema"` when contract files include a draft URI)
- Replace deprecated `use_container_width` with `width="stretch"` (Streamlit ≥1.57)
- **Example: Tableau → Semantic** — Generate selectors (step, how-to-build, dashboards, preview mode) keep their values when Copilot opens; a saved `BRIEF.md` is loaded into the CoCo editor from disk; multiple `.md` files are switched with pills.

## [0.1.5] — 2026-08-09

Alpha follow-up: browser uploads into the agent workspace, safer transcript UX, Playwright e2e, and SBOM on GitHub Releases.
Published from temporary Trusted Publisher on [`lletourmy/streamlit-coco`](https://github.com/lletourmy/streamlit-coco); public tree also synced to [`DevoteamSP/streamlit-coco`](https://github.com/DevoteamSP/streamlit-coco).

### Added
- **File upload into `cwd`** — `upload_to_cwd()` (+ `UploadedPath`, `CwdUploadError`), optional `chat_input_bar(..., accept_file=…)`, and `cwd_uploader()`; demo `examples/cwd_upload_chat.py` (`make cwd-upload`); docs [`doc/api.md`](doc/api.md)
- **Copy-to-clipboard** — assistant messages + tool payloads via CCv2 copy control (`show_copy=` on `panel()` / `render_transcript()`)
- **Rich markdown / SQL highlighting** — fenced code blocks in chat render with `st.code` + language (SQL/Python/…); bash tool output uses highlighted code blocks
- **Transcript windowing** — optional `max_messages=` on `panel()` / `render_transcript()` with **Load earlier**
- **SBOM on release** — CycloneDX JSON attached to GitHub Release assets (`dist/sbom-v*.cdx.json`)
- **Browser UX e2e** — Playwright suite vs CoCo-free [`examples/e2e_ux_harness.py`](examples/e2e_ux_harness.py) (`make e2e` / CI); process doc [`doc/testing.md`](doc/testing.md)
- **Per-version release kits** — public [`doc/releases/`](doc/releases/README.md) (checklist, screenshots); outreach in **`doc-dev/releases/`** (LinkedIn, Medium, community — not synced)

### Changed
- **Copy control** — icon-only Material Symbols `content_copy` button (label is aria/tooltip only)
- Require **`cortex-code-agent-sdk>=1.0.7`** (`[sdk]` / `[dev]` extras)
- Security workflow: drop CodeQL (private org needs GHAS license); keep gitleaks + pip-audit

## [0.1.0] — 2026-08-06

First PyPI release of `streamlit-coco` (alpha).
Published from temporary Trusted Publisher on [`lletourmy/streamlit-coco`](https://github.com/lletourmy/streamlit-coco).

### Added
- **Product Backlog Desk** — multipage demo (`examples/backlog_desk/`, `make backlog`): Board / Epic / Ticket / Release with right-rail Copilot over local JSON/Markdown
- **Headless multi-turn** — `CocoSession.stream()`, `await session.run(prompt)`, `execute_plan()`, `set_permission_mode()`; extended `examples/headless_pipeline.py`
- **Streamlit-free core imports** — lazy UI exports so headless scripts never load Streamlit
- **Plan mode Execute CTA** — native `render_plan_banner()` in `panel()`; CCv2 banner **Execute plan** trigger
- **Edit/Write unified diff** — approval + transcript previews via `difflib` (`tool_extract.unified_diff`)
- **Pluggable text renderer** — `text_renderer=` on `panel()` / `render_transcript()` / `render_output_field()`
- **App-owned `request_input`** — form + optional multi-field `schema=`
- Dual-repo publish — `make sync-release` / `scripts/sync_release.sh`; guide [`doc/deployment/publish.md`](doc/deployment/publish.md); Apache-2.0 `LICENSE`
- GitHub CI/CD (ci / security / release + PyPI publish on `v*` tags)
- API reference [`doc/api.md`](doc/api.md); local deployment docs [`doc/deployment/local.md`](doc/deployment/local.md)
- Typed errors (`streamlit_coco.errors`); `require_environment()`
- NDJSON fixture corpus (`tests/fixtures/ndjson/`)
- Feature docs + checklist sign-offs (panel, approvals, tools-display, structured-output, chat-ccv2, headless, text-renderer)
- `doc-dev/` — development-only docs (excluded from sync + sdist)

### Changed
- **Compact tool cards** — collapsed expanders (family · status · meta); auto-open on error; CCv2 `<details>` parity ([`doc/features/ask-coco/ask-coco.md`](doc/features/ask-coco/ask-coco.md))
- Temporary PyPI release surface: [`lletourmy/streamlit-coco`](https://github.com/lletourmy/streamlit-coco) until DevoteamSP is PyPI-validated
- Clear tool “running” captions when done (SDK `UserMessage` / NDJSON tool results)
- CCv2 skill hygiene — AbortController cleanup; pause `run_every` on pending approval; `isolate_styles=True`
- Preferred pattern docs: `panel()` + app-owned input; PRD / roadmap reconciled with Phase 3
- Package / README URLs point at the public release repo; development stays on `streamlit-coco-dev`
- Examples / chat demo polish (session bootstrap, sidebar badges, Settings popover, test-prompt toggle)
- CCv2 `chat()` registration cached (`@lru_cache`)

### Fixed
- Grep / Glob completed cards: compact summary instead of full result dumps
- AskUserQuestion: free-form / “Other…” options always last
- Security workflow: free Gitleaks CLI instead of `gitleaks-action@v2` (org license)
- Headless example: separate event loops for `query()` vs `CocoSession` (SDK cancel-scope teardown)

### Security
- Transitive `cryptography` → `50.0.0` (Dependabot); `pyopenssl` → `26.4.0`; `GitPython` already at `3.1.58`

---

## [2026-07-24]

### Added
- **Tools display & user interactions** — full spec + implementation ([`doc/features/ask-coco/ask-coco.md`](doc/features/ask-coco/ask-coco.md))
  - Meaningful bordered tool cards (no default JSON expanders) for Glob, Grep, Read, Write, Edit, Bash, SQL / `sql_execute`, AskUserQuestion, ExitPlanMode, and generic / MCP tools
  - `streamlit_coco.tool_names`, `tool_extract`, `tool_cards` dispatch; CCv2 frontend parity
  - AskUserQuestion UI: radio / multiselect, **Other…** free-text, Submit / Cancel; always routed through `can_use_tool`
  - SQL card: query code block + dataframe / text results; SQL preview on approval
  - ExitPlanMode: Approve plan / Reject (with optional feedback); never “Always allow”
  - CoCo debug mode (`STREAMLIT_COCO_DEBUG` / `COCO_DEBUG` / `st.session_state["coco_debug"]`) for collapsed **Raw tool payload**
- Feature checklist + `display_*` test prompt pack ([`doc/features/ask-coco/test-checklist.md`](doc/features/ask-coco/test-checklist.md), [`examples/testdata/prompts.json`](examples/testdata/prompts.json) v2 — 50+ prompts)
- Chat demo: Plan mode toggle, debug checkbox, test-prompt runner by category

### Changed
- Approval button order (left → right): **Approve once** · **Always allow** · **Deny** (Deny rightmost); AskUser Submit · Cancel; plan Approve · Reject
- Tool approvals show family-specific previews (path, content, Before/After, command, SQL) instead of raw JSON by default

---

## [2026-07-23]

### Added
- `streamlit_coco.bootstrap` — `check_environment` / start gate helpers, `get_or_create_session`, `chat_input_bar`, `reset_session`, `stop_session`
- `streamlit_coco.diagnostics` — `CocoEnvironment` probe (CLI, SDK, Snowflake config) without starting an agent
- Session readiness lifecycle — `CONNECTING` → `READY` / `ERROR`, `ensure_ready()`, init metadata capture
- Soft status chrome in `panel()` — Starting / Thinking / tool activity / Needs approval without remount flicker
- DSP N1 feature test checklists under `doc/features/*/test-checklist.md`
- `doc/roadmap.md` — Now / Next / Later plan aligned with the PRD
- `Makefile` targets for install, test, lint, format, check, build, and example apps
- Cursor rule pinning Cortex Code Agent SDK docs as source of truth

### Changed
- Preferred app pattern documented as `panel()` + `chat_input_bar` / `st.chat_input` (legacy `chat()` retained)
- `doc/prd.md` and `README.md` synced to the implemented `panel()`-first API and package layout
- Example `examples/chat_app.py` simplified around bootstrap helpers

### Fixed
- Avoid double-display of Snowflake connections TOML path in the environment / start gate UI
- `chat_input_bar` — graceful fallback when Streamlit lacks `submit_mode` (< 1.59)
- Session status skeleton — fallback placeholder when `st.skeleton` is unavailable (< 1.59)

---

## [2026-07-22] — Alpha baseline (shipped)

Core library and preferred Streamlit UX first landed:

- [x] Pip-installable package + `CocoOptions` / `CocoSession` / `query()`
- [x] Native UI: `panel()` + app-owned input (`chat_input_bar` / `send_prompt`)
- [x] Streaming transcript, tool cards, Stop, fragment polling
- [x] Human-in-the-loop approvals (`require_approval_for`, Deny / Approve once / Always)
- [x] Structured output (inline JSON or `on_structured_output`)
- [x] Legacy CCv2 `chat()` (still supported)
- [x] Examples: chat, approval gate, structured output, headless pipeline

### Added (detail)
- Initial `streamlit-coco` package (`0.1.0` alpha): Python API + Streamlit embedding for Snowflake CoCo
- Normalized `CocoEvent` model and unit tests (`tests/test_core.py`)
- Legacy CCv2 `chat()` component with static frontend assets under `streamlit_coco/frontend/`
- `doc/prd.md` and `README.md`

---

<!-- Notes:
- Link PRs/issues when available: (#42) or (DevoteamSP/streamlit-coco-dev#42)
- One entry per user-visible change
- Security fixes always under "Security", never under "Fixed"
- Update [Unreleased] as you go; on release: move to ## [X.Y.Z] — YYYY-MM-DD, clean empty subsections, refresh doc/roadmap.md
-->
