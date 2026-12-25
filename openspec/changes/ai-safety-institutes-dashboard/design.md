# Design

## Context

See `proposal.md` for motivation and the accepted product decisions. This is a new standalone project folder; there is no existing application code, build pipeline, or deployment target. The only input is the user's CSV at `C:\Users\AMANDEEP SINGH\Downloads\AI Safety Institutes - Sheet1.csv`, which has 87 rows, 14 named columns, an unnamed trailing notes column, multiline quoted cells, and free-text locations without coordinates.

## Goals / Non-Goals

**Goals:**
- Produce a cleaned, inspectable dataset and a browser dashboard that works locally with minimal setup.
- Keep every accepted curation decision reproducible from the untouched source CSV.
- Make coordinates and category normalisation reviewable rather than hidden.

**Non-Goals:**
- No user accounts, login, or live data feed.
- No editing of organisation records from the UI.
- No publishing of the 31 internal analyst notes.
- No changes to the Taskly app in `Default Project`.

## Decisions

### Zero-build static front end
Use a single `index.html` with HTML/CSS/JavaScript plus a generated `institutes.json`, served by a small standard-library Python HTTP server (matching the style the user already has in `Default Project`). Alternatives considered: a React/Vite app (adds npm install and build steps) or a pure file:// HTML page (browser restrictions can block fetching JSON). A local Python server avoids both while keeping dependencies at zero.

### CSV-to-JSON preparation script
Write a Python script (`tools/prepare_data.py`) using only the standard library `csv` module, which handles multiline quoted fields correctly. The script reads the original CSV, applies an explicit typo correction map, removes the duplicate `OWASP GenAI Security Project` Standards Body row, drops column 15 (internal notes), splits comma-separated multi-value fields into arrays, adds a derived `country` field, attaches coordinates and `locationPrecision`, and writes `institutes.json`. Keeping the transformations in a script makes them auditable and repeatable when the CSV is updated.

### Explicit location lookup table
Maintain `tools/locations.json` mapping each distinct location string (69 city-level, 12 country-only, 5 vague, plus the blank Humane Intelligence row) to `{ country, lat, lon, locationPrecision }`. Country-only and vague entries use an approximate country centre and `locationPrecision: "country"`; Humane Intelligence is mapped to USA country level per user confirmation. This avoids relying on an external geocoding API or network access at runtime, and makes the 18 approximate placements explicit.

### Marker grouping by rounded coordinates
Group organisations by their coordinates (rounded to a small tolerance) so identical city or country points become one numbered bubble. Clicking a bubble opens a list of its organisations; selecting one opens the detail card. This keeps dense locations such as San Francisco (4), London (4), Berkeley (3) and the USA country-level point readable.

### Eight dropdowns with AND semantics
Populate each dropdown from distinct normalised values in `institutes.json`. Maintain an eight-element filter state; an organisation is included when for every non-"All" field its tag array contains the selected value. Re-render markers and the "Showing X of 86" count on every change.

### MongoDB backend with read-only dashboard access
Run a local MongoDB Community Server (`mongod --auth`) on `127.0.0.1:27017` with a database `ai_safety_institutes` and collection `organisations` seeded from `institutes.json`. Two users are created by `tools/setup_mongo.py`: `dashboard_reader` with the built-in `read` role scoped only to `ai_safety_institutes`, and `dashboard_admin` used only by `tools/seed.py` for writes. Generated passwords are stored in `.env` (gitignored) as `MONGO_READ_URI` and `MONGO_ADMIN_URI`. `server.py` exposes `GET /api/organisations` and `GET /api/health` using `MONGO_READ_URI` only, and blocks dotfile requests so `.env` can never be fetched over HTTP. The browser only sees organisation JSON — never MongoDB credentials. `institutes.json` remains the reproducible seed source, and `pymongo` is the only Python package required.

### World map rendering
Use an embedded SVG world map with an equirectangular projection so coordinates map linearly to x/y positions with no external map tile service or internet requirement. Include zoom/pan controls for reading dense regions such as the US East Coast and Europe. (Alternative considered: Leaflet with online tiles, which adds a CDN dependency and offline failure mode.)

## Risks / Trade-offs

- [Country-level points are approximate] → Mitigated by showing "exact city not known" on the detail card and keeping the location lookup table editable.
- [US and UK concentration] → ~43 of 86 organisations are in the USA and 8 in the UK; numbered bubbles plus zoom/pan keep the default world view legible.
- [Spelling fixes are editorially chosen] → Mitigated by keeping the source CSV untouched and storing all corrections in a visible map inside `prepare_data.py`.
- [Embedded SVG outlines are less detailed than tile maps] → Acceptable because the purpose is dot plotting and regional orientation, not street-level geography.
- [Source CSV lives outside the project folder] → Mitigated by committing a copy of the original CSV into the project as read-only input so the build is reproducible.
- [MongoDB credentials could leak] → Mitigated by `.env` being gitignored, blocked by the HTTP server, and never sent to the browser; the dashboard connection uses a read-only user with no write or admin privileges.

## Open Questions

- Which specific map projection / coastline detail level is preferred once a first render is visible.
- Whether clicking a map bubble should also update the sidebar dropdowns (not requested; default is no two-way sync).
