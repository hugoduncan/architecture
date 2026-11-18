# Implementation notes

## 2026-11-17 — baseline measurements (task creation)

Viewer at `b8eeafb`, this repository, headless Chrome, 1440×1000 px, VIEW-R2
selected, Working state, no filters. Measured with element bounding boxes.

| Region | y (px) | height (px) |
|---|---|---|
| `.explorer` grid | 164 | 31,212 |
| `#model-summary` (left column) | 519 | 417 |
| `#list` (142 rows) | 951 | 30,409 |
| `#detail` | 286 | 2,601 |
| incoming relationships (3 rows) | 1,363 | 816 |
| neighborhood SVG | 2,597 | 290 |
| structural findings (95) | 31,396 | 41,655 |
| freshness findings (220) | 73,071 | 178,153 |
| page | 0 | 251,256 |

- `main` maximum width is 70rem (1120 px). Content starts at x = 160.
- The `node --content` read gives edges as `{source, target, kind, pin,
  reviewable}`. It does not give endpoint titles. The `graph` read has titles.
- `renderMembership` already annotates relationship rows from the graph
  observation. Endpoint titles can use the same path.
- `render.mjs` comment: "SVG is a view of this node read only; relationship lists
  own navigation." This implements VIEW-D18.

## 2026-11-17 — mockups

Four static mockups are in [mockups/](mockups/index.html). All use the shared
`mockup.css`. `mockups/generate.py` writes the HTML files from shared data
fragments. Edit it, not the HTML, then run `python3 generate.py`. At 1440×900 px, the page does not scroll in any mockup; panes scroll
independently. The mockups have no behavior and no narrow-width layout.
