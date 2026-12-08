# Product

## Purpose
"Shift Happens": a browser-based conference talk deck for IT-Tage 2026 (Frankfurt, December 2026),
titled "DevRel als Treiber der KI-Transformation in der Softwareentwicklung". It is DEVK-branded.
The current version is Draft 0.7 (24.11.2026), which is **not approved for external release**.

The talk covers what Developer Relations is, the DEVK DevRel team's place in the platform, how team
needs were understood, the move toward AI, why devkcode (built on OpenCode) was created, the developer
journey with a small live demo, and lessons learned.

## Users
- **Speakers** (two presenters) present the deck and use the speaker notes.
- **Editors** edit one Markdown file per slide, rebuild and test.
- **Viewers** are project members with access to the protected Pages preview, or the audience via PDF.

## Key features
- 27 main slides plus 3 backups, timed for a 45-minute slot (43 minutes allocated, including an 8-minute demo).
- Fully offline: one generated `index.html` plus `deck.css` and `deck.js`. No CDN, no network, no storage.
- Keyboard, button and touch navigation; overview (`O`), speaker notes (`N`), fullscreen (`F`),
  deep links via `#slide-id`, and 16:9 print/PDF output of all slides without notes.
- Speaker notes are embedded in the HTML. They are **not private**.
- Publishing: GitLab Pages (private, members only) ships runtime files only. The GitHub Pages workflow
  also removes the speaker-note content before deploying.

## Content rules
- Make no claims about productivity percentages, realized savings or completed migrations.
- Mark future plans, concepts and prototypes as such.
- Every slide lists source IDs. The source mapping (`SOURCES.md`), `PLAN.MD` and `REVIEW.md` are internal
  and gitignored here. Never publish them or link them from the deck.
- The demo (`DEMO.md`) uses a synthetic Java repository and stays local only: no commit, no push, no deployment.
