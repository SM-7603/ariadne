# Handoff brief

## Starting a new chat

Attach `SM-7603/ariadne`, read this file, check for any open PRs, then do what "Next" says.

## Where things stand (2026-12-09, going public)

- Two editions work: `editions/agent-lexicon/` and `editions/middle-earth/`. Both are also published as private Claude artifacts (slugs in PROJECT-NOTES).
- `python3 tests/run_tests.py` gives 48/48, ALL GOOD.
- v0.1 to v0.4 are all merged into `main` (PR #1: v0.1 to v0.3 and the docs; PR #2: v0.4). No PR is open for code.
- The project is registered in Orca at `~/code/projects/ariadne`.
- The repo is going **public** (Shubham, 2026-12-09), with an MIT licence. Circe stays private; nothing from it goes here.
- GitHub Pages: Shubham turns it on after making the repo public (Settings → Pages → Deploy from branch → `main` / root). Live at `sm-7603.github.io/ariadne`.

## What it is

A 3D concept-graph glossary. Each edition is one HTML file: the content (`CATS`, `RAW`) sits at the top of the script and the engine below it. Canvas 2D does the drawing, with a custom perspective projection. The layout is a one-time 3D force pass.

## Code that matters (in each edition's script)

- `RAW` and the data format: see PROJECT-NOTES.
- The build-graph block: slugs, two-way links from the link column and `[[refs]]`, the force layout, node radius from link count.
- `frame()`: camera easing, projection, fireflies (Middle-earth), edges and particles, nodes, the selection ring, label placement with collision, tooltip.
- `select()` / `close()` / `refocus()`: camera goals, panel, hash, visited set, trail.
- `render()`: panel HTML. `applyFilter()`: search and family filter.
- Storage keys: `lex.seen`, `lex.trail`, `lex.pal`, `lex.snd`. Both editions share the `lex.` prefix but use different ids. Fine for now; note it if editions ever share an origin.

## Broken or unconfirmed

- Not checked on a real phone, tablet or in Safari.
- Web fonts are untested in CI (offline); fallbacks were used in the screenshots.
- The Middle-earth edition copies the engine code. A fix to one edition must be made to the other too.

## Next

1. Shubham: make the repo public, turn on Pages, try both editions on his phone, and report anything odd.
2. Fix whatever the phone test turns up and record it in the journey.
3. Split engine and data (PROJECT-NOTES → Later ideas), then a markdown importer, which leads straight toward Circe.

## Working rules

- Original writing only: no copied definitions, no quotes from books or films.
- Each edition stays a single file that opens from disk.
- Run the suite before every push. A new behaviour gets a check.
- Commits are authored as Shubham; no attribution lines.
- No personal data in screenshots. Crop browser chrome out of references.
