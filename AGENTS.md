# AGENTS.md — The Waste Land Reader

Plain-English project guide for any AI coding assistant working on this repo.

## What this project is
A static, zero-server, poem-first annotated reading edition of T. S. Eliot’s *The Waste Land* (1922). It opens directly from `index.html` (including via `file://`) with zero build tools or backend required.

## Core design rules (do not break)
1. **The poem owns the page.** Never inject editorial summaries, speaker banners, or UI instructions between or above Eliot’s lines.
2. **Zero poem shift.** Notes float in the right margin (`position: fixed`) and size naturally to their content; opening or closing a note must move the poem by `0px`.
3. **1922 modernist restraint.** Cool rag paper (`#f8f7f3`) / Night Fog (`#131518`), Libre Caslon Text + IBM Plex Sans + GFS Didot, Thames slate-blue accent (`#25465d`). No pill-badge clusters, no nested bordered boxes-inside-boxes, and no lifting colors/fonts from the *Anatomy of Melancholy* reader.
4. **Honest provenance & CC BY-SA compliance.** Keep `wasteland.windingway.org` CC BY-SA 4.0 attributions intact on adapted notes and clearly separate Eliot’s 1922 Notes, primary sources, Pound’s 1922 draft notes, and editorial commentary.

## Key files
- `index.html` — Main single-page reader shell.
- `assets/edition.css` — All styling (light/dark themes, typography, floating margin note, atlas, companion tabs).
- `assets/reader.js` — All interactivity (annotations, 7-language switcher, Leaflet/Esri Literary Atlas, Search, Contents drawer, `localStorage` preferences).
- `assets/edition-data.js` — Pre-bundled edition data loaded cleanly on `file://` (mirrors `data/edition.json`).
- `data/edition.json` — Inspectable structured edition data (433 lines, 101 annotations, 51 Eliot notes, 28 GPS locations, 19 scenes, 8 Tarot cards, 33 sources, 12 motifs).
- `data/scholarly_enrichment.py` & `data/build_data.py` — Source enrichment layer and data builder (`py data\build_data.py`, requires cached raw Winding Way extracts if rebuilding from scratch).
- `assets/fonts/` & `assets/vendor/` — Self-hosted OFL fonts and Leaflet 1.9.4.

## How to verify changes
- Open `index.html` directly via `file://` in Chromium/Edge and verify **0 console errors and 0 page errors**.
- Check that the poem stays stationary (`0px` horizontal shift) when opening/closing notes, `[×]` and `Esc` dismiss the floating note completely, and the Leaflet/Esri Atlas loads real tiles cleanly in both Rag Paper and Night Fog modes.
