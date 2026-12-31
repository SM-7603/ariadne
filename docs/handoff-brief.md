# Handoff brief

## Starting a new chat

Attach `SM-7603/ariadne`, read this file, check for any open PRs, then do what "Next" says.

## Where things stand (2026-12-31, v0.6 alive threads)

- **v0.7 (Wandlight Lexicon, the Harry Potter edition)** is on branch `harry-potter-edition`, with a PR into `alive-threads`. Merge v0.6 first; then point this PR at `main`. Only `editions/wandlight/`, the landing page, tests and docs change; the other two editions are untouched.
- Two editions are live: `editions/agent-lexicon/` and `editions/middle-earth/`. Both are also published as private Claude artifacts (slugs in PROJECT-NOTES).
- v0.1 to v0.5 are merged into `main`. v0.6 (alive threads, from Shubham's computer recording of the reference) is on branch `alive-threads` in its own PR.
- `python3 tests/run_tests.py` gave 51/51 on v0.5. v0.6 adds 22 checks (73) and v0.7 another 43 (116) that **have not been run yet**: no browser was available when it was built. Run the suite first.
- The project is registered in Orca at `~/code/projects/ariadne`.
- The repo is **public** with an MIT licence. Circe stays private; nothing from it goes here.
- GitHub Pages is on, from `main` / root. Live at `sm-7603.github.io/ariadne`.

## What it is

A 3D concept-graph glossary. Each edition is one HTML file: the content (`CATS`, `RAW`) sits at the top of the script and the engine below it. Canvas 2D does the drawing, with a custom perspective projection. The layout is a one-time 3D force pass.

## Code that matters (in each edition's script)

- `RAW` and the data format: see PROJECT-NOTES.
- The build-graph block: slugs, two-way links from the link column and `[[refs]]`, the force layout, node radius from link count.
- Phone camera (v0.5): `baseD()` overview distance, `fitD()` framing on select, `SHF`/`TOPM` sheet share and header margin, near-camera fade in the projection loop, smoothed flick velocity in the pointer handlers.
- Motion (v0.6): `spring()` (critically damped, used for the camera, the panel offset and the small orbit), `A[]` (what each sphere shows now, always easing toward what it should show), `stars` (whose threads are out, how far they've spooled, how visible they are), `lagY` / `lagP` (the trailing view direction that makes threads bow), `unspool()` / `TREE` (the opening, breadth-first along real links).
- `frame()`: camera, positions, projection, fireflies (Middle-earth), threads and the light on them, spheres, the selection ring, labels (decide, then fade), tooltip.
- `grab` / `pull` / `letGo()`: the phone sheet's swipe down. The header strip (`.ph`) is the handle and stays put while the text scrolls.
- `openMenu()` / `startHold()` / `menuByKey()`: the menu, by right click, by press and hold, by M or the menu key. `setPal()` is the one way to set a colour, `linkTo()` and `copy()` the one way to copy; `byHand()` hands the text over when copying is blocked.
- `turnPage()`: the outgoing entry's copy (`.ghost`) and the direction the new words come from. Paper colours are registered with `@property` and animated on `:root.live`; `readCols()` follows them while `fadeTill` is ahead.
- `select()` / `close()` / `refocus()`: camera goals, panel, hash, visited set, trail.
- `render()`: panel HTML. `applyFilter()`: search and family filter.
- Wandlight only: `BOOKS`, `CALL` (what people are called in running text), `LK` / `wire()` (each link knows the book it belongs to; `nb` and `E` hold only what's on show), `isIn()`, `setUpto()` (the shelf), `HOME` (where the view rests on a short shelf), `A[i].v` (an entry coming out or going away), `weather()` (snow, sparks, candles), `glow()`, `SPELL` (the three words), `light()` / `wins` (the castle windows). The castle is an inline SVG behind the canvas, coloured by the same CSS variables, so it fades with the paper colour.
- Storage keys: `lex.seen`, `lex.trail`, `lex.pal`, `lex.snd`. Agent Lexicon and Middle-earth share the `lex.` prefix. Wandlight uses `wand.`.

## Broken or unconfirmed

- v0.6: Shubham tried the Middle-earth preview on his Android phone (2026-12-31): "This feels very good". He tried the swipe-to-close there too ("Amazing"); it showed text behind the bar, fixed since and to be looked at once more. No automated run in a real browser yet.
- v0.4 was tried on Shubham's Android phone (recording, 2026-12-09); v0.5 not yet. Tablet and Safari unchecked.
- Web fonts are untested in CI (offline); fallbacks were used in the screenshots.
- **On the live site, Agent Lexicon and Middle-earth wipe each other's progress** (and share the paper colour key): both sit on the same address and save under `lex.`, and each keeps only the ids it knows. Found while building v0.7, not fixed there. The fix is one prefix per edition, plus carrying over what people already saved.
- Wandlight: the shelf, the castle on a real screen, the panel's new parts and the fonts have only been seen drawn outside a browser, or not at all.
- The editions copy the engine code. A fix to one must be made to the others too.

## Next

0. Shubham tries Wandlight (v0.7) and says how it feels.
1. Run the suite on v0.6 and v0.7, then Shubham looks at the bar once more on his phone and tries the whole thing on a computer.
2. Once it feels right, bring the motion to other projects. These parts carry over as they are: `spring()`, the eased `A[]` state, threads with slack, `turnPage()`, and the `@property` colour fade.
3. Next phone items from his review: stops for the sheet handle (peek / half / full; swipe down to close is done), pinch that zooms between the fingers.
4. Split engine and data (PROJECT-NOTES → Later ideas), then a markdown importer, which leads straight toward Circe.

## Working rules

- Original writing only: no copied definitions, no quotes from books or films.
- Each edition stays a single file that opens from disk.
- Run the suite before every push. A new behaviour gets a check.
- Commits are authored as Shubham; no attribution lines.
- No personal data in screenshots. Crop browser chrome out of references.
