# Release notes bank — 0.3.2

## Headline (one line)

> CoCo's Mermaid diagrams are drawn in the window, offline, with nothing sent anywhere.

## Top 3 user-visible wins

1. **A diagram, not a code block** — a finished ` ```mermaid ` block is drawn, with a Diagram / Code switch and a Copy of the source; it follows the light or dark look.
2. **Never half-drawn** — a block CoCo is still writing stays code; a diagram Mermaid cannot read shows its code and the error.
3. **Safe and offline** — Mermaid is vendored (MIT), strict security level, loaded in the browser only when the first diagram appears; no request leaves it, so it works in Streamlit in Snowflake. `Features(diagrams=False)` turns it off.

## Learnings (candid)

- The cost is size: about 3.5 MB in the package (`mermaid.min.js`).
- The compat snapshot `api_0.3.2.json` records the new `Features.diagrams` switch.

## Explicit non-goals this cut

- Other diagram languages; editing a diagram in the window; exporting an image.
