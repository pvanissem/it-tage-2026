# Structure

## Layout
```
slides/NN-name.md        one slide per file (content + speaker notes) – the only content source
deck.json                deck metadata: title, subtitle, event, version, speakers
slide_source.py          parser/validator for the slide format
build.py                 renders index.html (HTML templates, inline DEVK logo SVG)
index.html               GENERATED output – do not edit
deck.css                 all styling: tokens, per-layout rules, print
deck.js                  navigation, overview, notes, touch, fullscreen (IIFE, no deps)
test_deck.py             unittest suite
portraits/               local speaker photos (e.g. patrick.jpeg)
SLIDE_TEMPLATE.md        starting point for new slides (not part of the deck)
DEMO.md                  live-demo script
IDP DEVK.png             original platform graphic, not used at runtime
.gitlab-ci.yml, .github/workflows/pages.yml   Pages pipelines
```
Internal-only files (`PLAN.MD`, `SOURCES.md`, `REVIEW.md`, `public/`) are gitignored.

## Slide conventions
- **Filename:** `NN-kebab-name.md` (at least two digits). The number sets the order; files with the same number
  sort by name. To reorder slides, rename the files and keep `id` unchanged so deep links stay stable.
- **Front matter** (one `key: value` per line): `id` (unique lowercase kebab-case), `chapter`,
  `layout`, `minutes` (non-negative int) and `sources` (e.g. `[S01, D02]`) are required. `backup: true` and
  `portrait: portraits/x.jpeg` (only with the `speaker` layout) are optional.
- **Body:** `# Title` (the lines that follow, up to the first blank line, are part of the title), an optional lead
  paragraph, then `##` sections. `## Kernaussage` and `## Sprechernotizen` are required. The optional sections are
  `## Karten` (`### Card` with optional `> number:` / `> url:`), `## Code` (one ```` ```text ```` block)
  and `## Diagramm` (one ```` ```json ```` block, `platform` layout only).
- **Layouts:** hero, statement, cards, timeline, split, journey, pairs, platform, architecture,
  demo, terminal, evidence, closing, speaker.
- Body text is plain text. Inline Markdown and HTML are not interpreted. Keep slides short and move detail into the notes.

## Code conventions
- Python: stdlib only, small functions, and validation errors as `ValueError` with German messages that name the file.
- Generated HTML escapes every value via `esc()`. CSS is compact (rules mostly on one line per block), with section comments.
- The repo docs and UI text are in German. Code identifiers and comments are in English.

## Where things go
- New slide: copy `SLIDE_TEMPLATE.md` into `slides/`, then build and test.
- Deck-wide text: `deck.json`. Visual changes: `deck.css`. Behaviour: `deck.js`.
- New layout: add it to `LAYOUTS` in `slide_source.py`, add CSS in `deck.css`, and add tests.
