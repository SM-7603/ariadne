# Ariadne as a vision sketch for Circe

Circe aims to be a private second brain: it keeps what Shubham learns, builds and thinks, finds it again with evidence, and connects it. Its `docs/inspiration.md` already points at the AI Coding Dictionary: *the graph should make you curious enough to explore, but the knowledge should make you want to stay.* Ariadne is a hands-on version of that idea, small enough to play with today, before Circe's importer and search exist.

These are observations for later, not decisions or scope. Circe's vision and brief own its direction.

## What Ariadne already shows

- **Graph as navigation, not decoration.** The graph exists to get you to the next thing worth reading. Selecting a node opens content at once; its neighbours invite the next question.
- **A calm reading panel.** Short definition first, the full text with inline links, an example, a caution, then connections, much like a well-kept note.
- **Content apart from the interface.** Each edition is just `CATS` + `RAW`. Two very different looks run on one engine, the same way Circe means to keep knowledge independent of whatever renders it.
- **Gentle personal state.** Read-tracking dots, a trail of where you've been, "show me something I haven't read". For Circe that becomes "where did I stop?" and "what have I neglected?".
- **It works with a keyboard and deep links, and is designed for phones** (bottom sheet, pinch-zoom). A link can open one concept directly. Phone use is tested in an emulated mobile viewport only, not yet on a real device.

## What Circe would need beyond this

| Ariadne today | Circe later |
|---|---|
| Hand-written entries | Entries drawn from imported sources (conversations, notes, repos), each with **citations back to the original** |
| One kind of node | Ideas, decisions, projects, books, conversations, lessons |
| Plain "connects to" | Typed relationships: inspired by, contradicts, builds on, supersedes |
| One moment in time | A timeline: how an idea changed, with superseded versions kept |
| Read dots | Resume points: last milestone, open questions, next action |
| Static, shareable content (repo private for now) | Private, local-first, offline. Nothing leaves the machine. |
| About 60 nodes, all drawn | A focused neighbourhood around a search result; the full graph only on request |

## A possible path

1. Split Ariadne into engine and data, and load data from markdown files (one per entry, links as `[[id]]`).
2. Point that loader at Circe's synthetic fixtures for a read-only "concept neighbourhood" view of search results, with citations in the panel.
3. Add a time axis and node kinds once Circe's data model has them.

Circe and Ariadne both stay private for now (Shubham, 2026-12-08). Nothing from Circe's data, and no private material, ever goes into this repo.
