# Ariadne

**Follow the thread.** Ariadne turns a glossary into a living 3D constellation: every term is a sphere, every reference is a thread, and picking one flies you to it and opens a quiet reading panel. The graph makes you curious; the writing makes you stay.

Named for Ariadne, whose thread led the way through Daedalus's labyrinth. It is a working sketch of the knowledge explorer imagined for [Circe](docs/circe-vision.md).

**Live:** [sm-7603.github.io/ariadne](https://sm-7603.github.io/ariadne/)

![Middle-earth Lexicon: the One Ring in the Mordor palette](docs/journey/13-middle-earth-one-ring.jpg)

## Editions

Each edition is one self-contained `index.html` with no build step and no dependencies apart from Google Fonts.

| Edition | What it is | Open |
|---|---|---|
| **Agent Lexicon** | 63 terms of agentic AI coding (tokens, harnesses, context, handoffs), in plain language. Grey, grainy, minimal. | [`editions/agent-lexicon/`](editions/agent-lexicon/index.html) |
| **Middle-earth Lexicon** | 58 people, places, rings and deeds of Tolkien's world, with a book-versus-film note on each. Parchment, fireflies, a golden One Ring, and a password at the Doors of Durin. | [`editions/middle-earth/`](editions/middle-earth/index.html) |
| **Wandlight Lexicon** | 84 people, places, spells, creatures and turning points from the seven Harry Potter books. A midnight castle in the snow that lights one window for every entry you read, and a shelf that hides whatever comes after the book you're on. | [`editions/wandlight/`](editions/wandlight/index.html) |

<p>
<img src="docs/journey/04-agent-lexicon-entry.jpg" width="49%" alt="Agent Lexicon entry">
<img src="docs/journey/09-middle-earth-entry.jpg" width="49%" alt="Middle-earth on parchment: Sam">
</p>

## What you can do

- **Orbit and zoom**: drag to turn, scroll or pinch to zoom. Threads bow as you turn and settle after. The graph drifts on its own when left alone.
- **Hover** a sphere to light up its threads and read a one-line definition. **Click** to fly there and open the entry: short definition, full text with links to other entries, an example exchange, a "beware" note, and its connections.
- **Right click** (or press and hold on a phone, or press **M**) for a menu: open or copy an entry, or search and change the paper colour from empty space.
- **Search** with `/`, then move through results with the arrow keys and open one with Enter. **Filter** by family from the legend.
- **Step** through entries with ← and →, or press **R** to jump to one you haven't read.
- **Track progress**: a dot in a sphere marks an entry you've read. Your count shows at the top right, and you can reset it from About. Progress stays in your browser.
- **Share** an entry with its link (`#environment`, `#the-one-ring`, `#lumos`), or copy it as markdown.
- **Sound** (off by default) and **paper colours**: grey, rose and night for Agent Lexicon; Red Book, Shire, Rivendell and Mordor for Middle-earth; Midnight Castle, First Snow, Common Room and Forbidden Forest for Wandlight.
- **Read along** (Wandlight): tap one of the seven spines, or press **1** to **7**, to stop the story at that book. Later entries, later threads and later paragraphs are put away until you move on. Three words typed in the search do more than search.
- Works on phones: the entry becomes a bottom sheet. Swipe its top strip down to put it away.

## Run it

Open an edition's `index.html` in a browser, or use the live site above. It is hosted on GitHub Pages from `main` (root), and the root `index.html` links all three editions.

## Make your own edition

Copy an edition and replace `CATS` (the six families) and `RAW` (one row per entry) in the script. Write links inline as `[[entry-id]]` or `[[entry-id:shown text]]`, plus a space-separated list of related ids at the end of each row. The test suite checks that every link resolves. Wandlight's rows also carry a book number and dated later notes. See [PROJECT-NOTES.md](PROJECT-NOTES.md) for the row format.

## Tests

```sh
python3 tests/run_tests.py     # ends with ALL GOOD
```

The suite needs Python with Playwright and Chromium. See [tests/README.md](tests/README.md).

## Docs

| File | What's in it |
|---|---|
| [docs/handoff-brief.md](docs/handoff-brief.md) | Where things stand and how to pick up in a new session |
| [PROJECT-NOTES.md](PROJECT-NOTES.md) | Decisions and why, data format, change log |
| [HISTORY.md](HISTORY.md) | Milestones by version |
| [docs/journey/](docs/journey/README.md) | The build in pictures, from first reference to now |
| [docs/circe-vision.md](docs/circe-vision.md) | What this prototype suggests for Circe |
| [docs/release-checklist.md](docs/release-checklist.md) | Steps before and after each version |

## Licence

[MIT](LICENSE), for the code and the original writing. Middle-earth, its people and places are names from J.R.R. Tolkien's work; the Middle-earth edition is unofficial fan content and claims no rights to them. The same goes for the Wandlight edition: Harry Potter names belong to J.K. Rowling and Warner Bros., and the edition is an unofficial fan project in its own words.

## Credits

Written and built by Shubham. Inspired by [The AI Coding Dictionary](https://www.aicodingdictionary.com/), written by Matt Pocock with the site designed by Vojta Holík. All definitions here are original writing. The Middle-earth edition is a fan-made companion, not affiliated with the Tolkien Estate or the films, and it quotes neither. The Wandlight edition is a fan-made companion too, not affiliated with or endorsed by J.K. Rowling, her publishers or Warner Bros.; it uses no text from the books or films, and no film art, crests, logos or lettering. The castle is drawn in code and is its own.
