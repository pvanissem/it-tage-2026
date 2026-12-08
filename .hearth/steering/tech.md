# Tech

## Stack
- **Python 3** (CI uses 3.12) for the build and tests, **standard library only**. There is no `requirements.txt`.
- **Vanilla HTML/CSS/JS** for the deck. There is no framework, bundler, npm or remote dependency.
- **Content** is a constrained Markdown format with YAML-like front matter, parsed by `slide_source.py`
  (not a general Markdown or YAML parser).

## Commands
```bash
python3 -B build.py        # regenerate index.html from deck.json + slides/*.md
python3 -B test_deck.py    # unittest suite (structure, parser, pipeline)
python3 -m http.server 8765 --bind 127.0.0.1 --directory .   # optional local preview
```
- The JS state tests run only if the optional Python package `quickjs` is installed; otherwise they are skipped.
- There is no linter or formatter configured.

## CI / deploy
- `.gitlab-ci.yml` is the active GitLab pipeline. On `main` it builds and tests, then publishes `index.html`,
  `deck.css`, `deck.js` and the listed portraits to private GitLab Pages.
- `.github/workflows/pages.yml` builds and tests, removes the speaker-note content from `index.html`,
  then deploys to GitHub Pages.
- `gitlab-pages.example.yml` is a reference copy only.

## Constraints
- `index.html` is generated. Never edit it by hand, and rebuild and commit it after changes to the slides.
  A test checks that it matches the current sources.
- Keep everything offline: no external URLs for scripts, styles or fonts. House fonts (Ahkio, Univers Next Pro)
  load only via `local()`, with system fallbacks. Font files are never committed.
- Brand colours are CSS custom properties in `deck.css` `:root` (DEVK green `#008746`, dark `#005437`, etc.).
- Tests expect 43 total minutes and 8 demo minutes. If the timing changes on purpose, update the tests and docs too.
- New portraits must be added to the Pages copy steps in both CI files and to the tests.
- Card URLs must be absolute HTTP(S). Internal links must not appear in the published HTML.
