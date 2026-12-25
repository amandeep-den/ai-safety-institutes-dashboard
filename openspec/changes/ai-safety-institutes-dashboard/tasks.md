# Tasks

## 1. Project scaffolding and source data

- [x] 1.1 Copy `C:\Users\AMANDEEP SINGH\Downloads\AI Safety Institutes - Sheet1.csv` into the project as `data/source.csv` and verify the copy has 87 rows and 15 columns when parsed with Python's `csv` module
- [x] 1.2 Create a minimal `server.py` static file server using only the Python standard library and verify it serves `index.html` and `institutes.json` from the same origin on `http://127.0.0.1:8000`

## 2. Cleaned dataset

- [x] 2.1 Create `tools/locations.json` mapping every distinct location string in the CSV to country, coordinates and `locationPrecision`, including the 18 non-city rows and USA country level for Humane Intelligence, and verify all 87 source rows resolve to an entry
- [x] 2.2 Implement `tools/prepare_data.py` to apply the typo correction map, trim whitespace, split comma-separated multi-value fields into arrays, drop the duplicate OWASP Standards Body row, exclude the unnamed notes column, and write `institutes.json`, then verify the output contains 86 records with no duplicate organisation names
- [x] 2.3 Verify `institutes.json` includes country, lat, lon and `locationPrecision` for every record, with 68 `city` records and 18 `country` records, and that no internal analyst note text appears in the output

## 3. World map and organisation details

- [x] 3.1 Build `index.html` with a centred SVG world map in an equirectangular projection, zoom/pan controls, and markers plotted from `institutes.json`, and verify all 86 organisations appear on load
- [x] 3.2 Group organisations sharing the same coordinates into numbered bubbles that open a list of the organisations there, verifying that San Francisco, London, Berkeley and the USA country-level point each show one numbered bubble with the correct count
- [x] 3.3 Implement the organisation detail card with all 13 populated fields and the "exact city not known" note for `country` precision records, and verify both a city-level and a country-level organisation display correctly

## 4. Sidebar filters

- [x] 4.1 Add the eight dropdowns (Country, Organisation Name, Organisation Type, Role in AI Evaluation, Evaluation Type, Evaluation Focus Areas, Evaluation Stage, Standard Frameworks Used) populated from distinct normalised values, each defaulting to "All", and verify no near-duplicate options appear
- [x] 4.2 Implement AND-across-dropdowns / any-tag-within-a-dropdown filtering with highlighted matches, faded non-matches, "Showing X of 86", and "Clear all", and verify a combined filter such as `Country = USA` plus `Evaluation Type = Red teaming` produces the expected count

## 5. MongoDB backend and dashboard access rights

- [x] 5.1 Install MongoDB Community Server 8.0.14 locally, start `mongod` with `--auth`, create `dashboard_reader` (read-only on `ai_safety_institutes`) and `dashboard_admin` (write access for seeding) via `tools/setup_mongo.py`, and store generated URIs in gitignored `.env`
- [x] 5.2 Seed all 86 organisations from `institutes.json` into `ai_safety_institutes.organisations` with `tools/seed.py`, and verify `dashboard_reader` is blocked from insert, update, delete, drop and admin commands
- [x] 5.3 Add `GET /api/organisations` and `GET /api/health` to `server.py` using `MONGO_READ_URI`, switch `index.html` to load `/api/organisations`, and block dotfile requests so `.env` is never served
- [x] 5.4 Verify in the browser that the dashboard loads 86 organisations from MongoDB, filters still work (e.g. `Country = USA` → 42 of 86), no credentials appear in page or network responses, and there are no console errors

## 6. Integration check

- [x] 6.1 Open the dashboard in a browser, exercise dropdowns, numbered bubbles and detail cards, and confirm the UI matches `openspec/changes/ai-safety-institutes-dashboard/specs/`

## Workflow follow-up

- Archive the change after review to publish its specs into `openspec/specs/`.
