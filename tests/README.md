# Tests

```sh
python3 tests/run_tests.py
```

This needs Python 3 with Playwright and a Chromium build (`pip install playwright && playwright install chromium`). It runs offline; web fonts fall back. It ends with `ALL GOOD`.

| Group | Checks per edition | Agent Lexicon | Middle-earth | Wandlight |
|---|---|---|---|---|
| Data: entries parsed, unique ids, every link and `[[ref]]` resolves, nothing unconnected, search meta | 5 | 5 | 5 | 5 |
| Desktop: deep link (and no title over it), every entry by hash, the old entry stepping aside, the paper colour fading, the right-click menu (3), ← / →, chip, controls visible with the panel open, Esc, search + Enter, counter, family filter, About, reset (2), no errors | 21 | 21 | 21 | 21 |
| Middle-earth only: password opens Moria, palette reaches Mordor | 2 | – | 2 | – |
| Wandlight only: every entry has a book and nothing links ahead of it, each shelf setting shows no later books, a link to a later entry is refused, one window lit per entry read, lumos and nox, alohomora, the shelf clear of the legend | 7 | – | – | 7 |
| Phone: no sideways scroll, bottom sheet, sheet leaves room then grows as you read, no text behind the bar at any scroll position, a short pull on its header eases back, a swipe down puts it away, press and hold opens the menu, moving cancels it, no errors | 9 | 9 | 9 | 9 |
| Phone, where a compass shows the turn: a flick keeps turning, a hold-then-lift doesn't | 1 | – | 1 | 1 |
| Agent Lexicon and Middle-earth on one address: old progress carried over, neither touches the other's | 2 | – | – | – |
| **Total** | | **35** | **38** | **43** (116, plus 2 shared = 118) |

## By hand

- Drag, scroll and pinch feel smooth; the camera eases to selected entries.
- On a phone: a flick glides on and slows; picking an entry frames it and its neighbours between the header and the sheet; pinching in never fills the screen with one sphere.
- Hover: threads spool out from the sphere and draw back when you leave; nothing blinks on or off.
- Drag hard and let go: threads bow behind the turn, then settle.
- Press → quickly several times: the camera changes course without a jolt, and only one entry shows in the panel.
- On a phone: hold the bar at the top of the sheet and swipe down to put it away; the text still scrolls, and the X still works.
- Right click a sphere and empty space; on a phone, press and hold. Try both near the screen edges, each colour, and copying a link and text.
- Wandlight: tap the spines 1 to 7. New entries come out along their threads, later ones fade, and the view settles on what's left. On a phone the shelf stays clear of the round buttons.
- Wandlight: each entry you open lights a window. The snow swings round as you turn.
- Sound on: soft tones on hover and select.
- Each paper colour reads well; system dark mode picks the night palette.
- Reduced motion (OS setting): no intro, no auto-rotation.
