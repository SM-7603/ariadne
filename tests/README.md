# Tests

```sh
python3 tests/run_tests.py
```

This needs Python 3 with Playwright and a Chromium build (`pip install playwright && playwright install chromium`). It runs offline; web fonts fall back. It ends with `ALL GOOD`.

| Group | Checks per edition | Agent Lexicon | Middle-earth |
|---|---|---|---|
| Data: entries parsed, unique ids, every link and `[[ref]]` resolves, nothing unconnected, search meta | 5 | 5 | 5 |
| Desktop: deep link, every entry by hash, ← / →, chip, controls visible with the panel open, Esc, search + Enter, counter, family filter, About, reset (2), no errors | 15 | 15 | 15 |
| Middle-earth only: password opens Moria, palette reaches Mordor | 2 | – | 2 |
| Phone: no sideways scroll, bottom sheet, no errors | 3 | 3 | 3 |
| **Total** | | **23** | **25** (48) |

## By hand

- Drag, scroll and pinch feel smooth; the camera eases to selected entries.
- Sound on: soft tones on hover and select.
- Each paper colour reads well; system dark mode picks the night palette.
- Reduced motion (OS setting): no intro, no auto-rotation.
