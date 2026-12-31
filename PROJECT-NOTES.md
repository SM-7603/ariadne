# Project notes

Last updated: 2026-12-31 (v0.7, Wandlight Lexicon)

## Facts

| Fact | Source |
|---|---|
| Inspiration is aicodingdictionary.com (Matt Pocock's writing, Vojta Holík's site). Shubham liked its minimalism most, including the About modal. | From Shubham, 2026-12-08 (screen recording + screenshots) |
| The reference has 71–72 terms in 7 sections, a 3D graph, a side panel (category, n / total, title, short definition, full definition with read more, "heard in the wild" chat, avoid, connects to, actions, prev/next), plus search, sound and theme buttons. | Measured from the recording and the page |
| Circe's `docs/inspiration.md` already names this site as a design reference for its future explorer. | Read from SM-7603/circe, 2026-12-08 |
| Both editions also run as private Claude artifacts: Agent Lexicon (`0e772ada-…`) and Middle-earth Lexicon (`78a24c82-…`). | Publish results |

## Decisions and why

- **One self-contained HTML file per edition, no framework or build step.** It opens anywhere, hosts on Pages and publishes as an artifact unchanged. Ruled out: three.js or d3-force-3d. The custom canvas projection is about 150 lines and fast enough for around 60 nodes.
- **Layout is computed once at load:** a 3D force pass (repulsion, springs on links, a pull toward one anchor per family), then scaled to fit. Nothing moves except the camera, a gentle float and the threads (v0.6), which keeps it calm.
- **Depth is shown with tone, not just size:** near spheres are dark and far ones fade toward the paper, like the reference, plus a small random tone per node for texture.
- **Original writing only.** The reference's definitions are not copied; Middle-earth quotes neither the books nor the films. "Beware" notes point out where the films differ from the books.
- **Repo name "Ariadne"** (proposed by Claude, 2026-12-08): the thread through Daedalus's labyrinth, next to Circe and Daedalus. Easy to rename if Shubham prefers.
- **Middle-earth v2 is a reskin of the same engine** (built by a patch script on v1). It is duplicated code for now; splitting engine and data comes later (see Later ideas).
- **Reset progress needs a second tap within 3.5 s.** `confirm()` is blocked inside artifacts, and a one-tap wipe is too easy to hit.
- **Public from 2026-12-09** (Shubham). It was private at first because it ties into Circe; it holds only original writing and no Circe data, so it can be public while Circe stays private. Commits carry Shubham's email, which he's fine with.
- **MIT licence** (Shubham, 2026-12-09) for code and writing. The README notes that Middle-earth names come from Tolkien's work and the edition is unofficial fan content. Without a licence file the code is "all rights reserved". Shubham to decide (MIT for code is the usual choice).

### Improvements over the reference

Search results list with keyboard selection and highlighted matches; family legend that highlights on hover and filters on click; hover tooltip with the short definition; read-tracking dots and an explored counter (with reset); "your trail" breadcrumb; R for a random unread entry; ← and → paging; links that deep-link and support the back button; camera fly-to that centres the node in the visible area beside the panel; phone bottom sheet; pinch-zoom; reduced-motion support; sound off by default with soft tones per family; several paper colours.

## Data format

```js
const CATS = ["Family 1", …];              // six families, the legend order
const RAW = [
  [name, familyIndex, short, full, more, question, answer, beware, "id id id"],
];
```

- `id` = name lowercased, accents and apostrophes removed, other runs of characters turned into `-` (`Helm's Deep` becomes `helms-deep`, `AGENTS.md` becomes `agents-md`).
- In `full` and `more`, `[[id]]` links with the entry's display name and `[[id:text]]` links with custom text. Links are made two-way automatically.
- `more` may be `""` (then there is no Read more).

Wandlight rows have two differences:

```js
[name, familyIndex, book, short, full, "4: later note | 7: later note", question, answer, mind, "id id@7 id"]
```

- `book` (1 to 7) is where the entry first matters. Everything but the later notes must hold for a reader who has just finished that book.
- Each later note opens with the book it belongs to and shows once the reader has got that far. Notes go in book order.
- A link shows from the later of its two entries' books. `id@7` holds it back further, and a link inside a later note waits for that note.

## Later ideas

- Split into `engine.js` and `editions/*/data.js`, with a tiny build that inlines them. That would make new editions a data-only change.
- A data importer from markdown (one file per entry), so an edition can be written as notes. This is the obvious bridge to Circe.
- A time dimension (entries placed by date) and "versions of an idea" for Circe.
- Self-host the fonts for offline use.
- Drag the sheet handle between peek, half and full (v0.5 only grows it when you scroll).
- Real touch testing on a tablet and in Safari.

## Change log

### v0.7: Wandlight Lexicon (2026-12-31)
Shubham: "Should we add a Harry Potter Flavor to it too, something as rich as the lotr one? With the new snow, I've started re-reading it." On the first book again, and has read them all before.
- **84 entries, 463 threads**, over all seven books: 10 students, 13 grown-ups, 11 from the Dark, 14 places, 19 spells and objects, 17 creatures and turning points. Each has a short line, a "From the library" text, dated later notes, an exchange overheard on a moving staircase (invented), and a "Mind the trick step" note, often on where the films differ.
- **The shelf.** Seven spines at the bottom left; tap one, or press 1 to 7, and the graph, search, counts, links and later paragraphs stop at that book. New entries come out along the thread of an entry already there. It starts with all seven books out, because Shubham knows the story.
- **A castle that lights a window for every entry read.** It replaces a plain "discovered" count. The great hall is always lit, so it's never quite dark. The castle is generic, drawn in code, and copies no film or book artwork.
- **Look:** Midnight Castle (the start, whatever the device's setting), First Snow, Common Room and Forbidden Forest. Snow swings round as you turn; the Common Room has sparks; candles hang in two of the four. Threads glow. Three spheres are special: the Stone is a red gem, Lumos a point of light, and the Invisibility Cloak is hardly there until you look at it.
- **Three words** in the search: lumos, nox and alohomora.
- **Name:** "Wandlight" is ours. "Harry Potter Lexicon" is a well-known fan site, so the name stays clear of it.
- **Originality:** own words throughout; no lines from the books or films, no film art, crests, logos or lettering. Fonts are Sorts Mill Goudy, Alegreya and Alegreya SC, all under the Open Font License.
- **Progress is saved under `wand.`**, apart from the other two. Building this showed that they shared one name and erased each other's progress on the live site; that's fixed in v0.6.
- **Facts** checked against the Harry Potter Wiki, Wikipedia, MuggleNet and book-versus-film lists where there was doubt. The books win over the films.
- The other two editions are untouched.
- **Tested** outside a browser (jsdom with a real 2D canvas and a hand-driven clock), at 1400×860 and 390×844: 24/24 for the new parts (all 84 entries at every shelf setting, with a check that no later title is named early), and the v0.6 behaviour checks: 25/25, 28/28 for the swipe, 47/47 for the menu, reduced motion included.
- **Not tested:** any real browser or phone. So the buttons, shelf, panel and landing-page card have not been seen on a screen, nor has `tests/run_tests.py` been run (118 checks expected).

### v0.6: alive threads (2026-12-31)
Shubham recorded the reference on his computer. His verdict: our own design is ahead in many ways, but certain things there "just feel so much more alive & smoother". Frame by frame, the difference was that nothing over there snaps: every change fades or glides, and the lines react when the view turns. Ours switched hover, labels, dimming and colours in a single frame, started flights at full speed and drew stiff lines. What changed (both editions):
- **Threads behave like threads.** They spool out from the sphere you point at, and the neighbour gives a small nudge when its thread arrives. They hang with a little slack, bow behind the view when you turn it, and settle. Light runs along them toward the chosen entry. Near threads are thicker than far ones.
- **Flights ease in and out.** The camera runs on a critically damped spring instead of jumping to full speed. You can change course mid-flight without a jolt. Long hops pull back a little on the way, and every flight turns the view slightly.
- **Nothing blinks.** Dimming, labels, the selection ring, family lines and sphere size all ease. Unrelated spheres turn to glass, so they no longer hide linked ones. A label that is showing keeps its place against near-equal rivals, which stops flicker.
- **The opening follows the links.** The best-connected entry appears where the title stood, and the rest unspool from it, step by step, along real links. The title clears about 0.4 s sooner.
- **Panel:** the sheet arrives first, then the words, block by block. Going from entry to entry, the old words step aside and the new ones follow from the side you're heading to.
- **Phone sheet: swipe down to put it away** (Shubham, after trying the preview on his phone: "I can't use gestures like hold it & put it away"). The whole header strip is the handle. The sheet follows the finger and the graph drifts down with it; a long pull or a quick flick closes it at the finger's speed, anything else eases back. The strip now stays in place while the text scrolls, so the bar and the X are always in reach. First version: text showed through beside the bar while scrolling (Shubham's screenshots), because a sticky element stops below its scroller's top padding. The scroller has no top padding on phones now, and the strip carries it.
- **A menu** (Shubham: "do we have the right click like thing that Matt has?", "Add it"). Right click, press and hold on a phone, or M. On an entry: open it, copy its link, copy its text. On empty space: search and the paper colours, each as a swatch. The entry's threads come out and the graph waits while the menu is up. Holding is cancelled by moving 8 px, a second finger or letting go early; holding text in the panel still selects it. If copying is blocked, the menu shows the text to copy by hand (before, it said "copied" even when it wasn't).
- **Paper colour** fades across the page and the graph together (0.7 s).
- The drift eases back about a second after you let go (it was a dead stop for three seconds, then a sudden start), and slows under the pointer.
- **Fixed:** opening a shared link drew half the title over the entry; label outlines had small spikes; the compass on phones reset to the computer's distance; a right click opened the entry under it; **on the live site the two editions erased each other's reading progress, trail and paper colour**, because both saved under the same names on the same address. Each now has its own, and what people already had is carried over.
- Kept on purpose: tones by depth, labels that don't collide, tooltip, legend, trail, phone framing and the closest zoom from v0.5.
- Nothing is copied from the reference: no code, text or look.
- **Tested:** both editions' own scripts run outside a browser (jsdom with a real 2D canvas and a hand-driven clock) at 1400×860 and 390×844: a port of the suite's behaviour checks plus the new ones, 24/24 and 26/26, reduced motion included, plus 44/44 and 47/47 for the menu, 11/11 for saved progress across both editions (the same steps fail on v0.5), 28/28 per edition for the swipe (short, long, quick, interrupted, begun on the X, on the text). Shubham tried the Middle-earth preview on his Android phone before the swipe was added and liked how it feels. Drawing work per frame in that setup, on the median: lower than v0.5 in 14 of 16 measurements; Agent Lexicon at computer size is slightly higher in flight (0.86 ms against 0.78) and while dragging (0.65 against 0.63).
- **Not tested:** the menu in a real browser or on a phone, the last sheet fix on a real phone, real frame rate, and `tests/run_tests.py` itself (75 checks expected). Safari.
- **Found, not fixed:** pinch still zooms to the screen centre.

### v0.5: phone feel (2026-12-09)
Shubham recorded both sites on his Android phone (Brave). His verdict: ours is ahead on features and atmosphere, but moving around Matt's feels more alive, and a chosen term stays readable above the sheet. What the frames and the code showed, and what changed (both editions):
- **Flicks died or misfired.** The spin speed was taken from the last pointer move only, so a real flick usually stopped dead, and lifting after holding still could fling it. Now a time-smoothed velocity drives a frame-rate-independent glide (decay .955 per 60 fps frame), capped, and zeroed if the finger rested for 90 ms. Touch drags turn a little faster than mouse drags.
- **Phone overview starts inside the cloud** (camera distance 560 instead of 780). The graph fills the width and rotating shows real depth, like the reference.
- **The camera frames each entry on a phone.** It used to back off to distance 720, which turned Sauron's cluster into a knot under the header buttons. `fitD()` now fits the node and the nearest 80% of its neighbours into the strip between the header and the sheet, and centres them there.
- **Nothing fills the screen up close.** Spheres within about 200 units of the camera shrink and fade; pinch and wheel stop at distance 300 (was 240, inside the cloud).
- **Threads of the chosen entry are easier to see:** thicker (1.2, 1.5 on phones), stronger, gold in Middle-earth, round travelling glints.
- **Phone sheet:** 58% of the screen (was 68%), growing to 88% once you scroll it; bigger body, chips and small-caps labels; small grey text darker (66% ink).
- Decided with Shubham: go for the biggest visible improvements first; features and atmosphere stay as they are.
- **Tested:** suite 51/51 ALL GOOD (3 new checks fail on v0.4); before/after screenshots at 360×720 (journey 14); flick measured by the compass: about 40° of glide in the first second after a moderate swipe, 0° after a hold (v0.4: 78° either way).
- **Not tested:** a real phone (synthetic touches only), Safari, how the glide feels at 120 Hz.
- **Found, not fixed:** pinch zooms to the screen centre, not between the fingers; lifting one finger of a pinch and dragging on can jump. The sheet doesn't shrink back until you close it or pick another entry.

### Public release prep (2026-12-09)
- Added an MIT `LICENSE`, a licence section in the README, a live-site link and `.nojekyll`, so Pages serves the files as they are.
- Docs no longer say "private for now": the brief, notes, checklist and Circe note are updated.
- Public check: no secrets, work names or links to private repos; every relative link resolves; suite 48/48.
- **Not tested:** the live Pages site and a real phone (Shubham to try after flipping the repo public).

### v0.4: selection on top, a cleaner Ring, Ring as the hero (2026-12-08)
- The selected sphere is now drawn last, so nearer spheres can't cover it (both editions).
- Middle-earth: the One Ring's hole is filled with the paper colour, so threads and spheres behind it don't show through.
- README hero image is now the One Ring entry in Mordor (Shubham's request); the pair below shows Agent Lexicon and parchment Sam, so nothing repeats. Journey picture 13.
- Repo stays **private for now** (Shubham, 2026-12-08), because it ties into Circe, which is a private work in progress.
- **Tested:** suite 48/48 ALL GOOD; zoomed screenshot of the Ring. **Not tested:** real phone, Safari, web fonts online.
- **Found, not fixed:** labels of covered spheres (e.g. Rivendell behind the Ring) can still show faintly through. Minor.

### v0.3: fixes, read-tracking clarity, reset, tests (2026-12-08)
- **Fixed:** with the panel open, the bottom-right controls were hidden under it. `--pw` was used but never set. Now `body.open{--pw:min(600px,44vw)}`, and 0 on phones.
- Phone: the camera sits further back when an entry is open, and the explored counter hides behind the sheet.
- About now explains the dot inside visited spheres (Shubham asked what the "donuts" were) and has **Reset progress** with a confirming second tap (Shubham's idea).
- Added `tests/run_tests.py`: 48 checks over both editions (data integrity, every entry by hash, keys, search, filter, reset, password, palettes, phone layout).
- **Tested:** the full suite in headless Chromium at 1400×860 and 390×844. The suite fails on v0.2, which proves the controls check catches the bug.
- **Not tested:** a real phone or tablet, Safari, the published artifacts' web fonts (the test browser is offline and uses fallback fonts), audio output.
- **Found, not fixed:** none.

### v0.2: Middle-earth edition (2026-12-08)
- Shubham asked for something fun with the same feel, "maybe better": 58 entries in six families, parchment with Shire, Rivendell and Mordor palettes, serif type (Cormorant Garamond, EB Garamond, Cormorant SC), drifting fireflies (embers in Mordor), a vignette, the One Ring drawn as a glowing gold ring, a compass that turns with the camera (click to reset the view), harp-like tones, and a `mellon` password that opens Moria.
- Panel sections renamed: Lore, Overheard at the Prancing Pony, Beware (book vs film), Roads lead to, Your road so far, Wander.
- **Tested:** screenshots at desktop, Mordor and phone sizes; the password; no script errors. **Not tested:** web fonts online.

### v0.1: Agent Lexicon (2026-12-08)
- Rebuilt the reference's feel from Shubham's screen recording: an intro title reveal, a rotating 3D graph with grain, depth-toned spheres and monospace labels, a focus state with threads and moving particles, and the slide-in panel with every section of the original.
- Added the improvements listed above. 63 original entries in six families.
- **Tested:** screenshots, search, panel. **Not tested:** phone.
