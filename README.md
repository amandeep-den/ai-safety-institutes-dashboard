# World AI Safety Institutes Dashboard

An interactive world map of AI safety and evaluation organisations. The dashboard reads its data from a local MongoDB database through a read-only dashboard account.

**Current dataset:** 87 organisations across 20 countries (source: `data/source.csv`, 88 rows including header).

**[Give feedback / report an issue](../../issues)** — suggestions, corrections to the data, and bug reports are welcome.

## What it does

- World map with organisations plotted at city level where known, or at country level with an "exact city not known" note
- Shared locations shown as numbered bubbles that open a list of organisations
- Search by name plus 8 cascading dropdown filters (Country, Organisation Name, Organisation Type, Role in AI Evaluation, Evaluation Type, Evaluation Focus Areas, Evaluation Stage, Standard Frameworks Used)
- Dropdown options show counts and narrow to only the organisations matching the earlier selections
- Detail card for each organisation, including website, roles, evaluation details, beneficiaries, funding, and main gaps
- Zoom, pan, and "Fit to results" map controls

## Run it locally

You need Python 3.10+, MongoDB Community Server 8.x, and `pymongo`.

1. Install the Python driver:
   ```
   python -m pip install -r requirements.txt
   ```

2. Create a data folder and start MongoDB with authentication:
   ```
   mkdir data\mongodb
   mongod --dbpath data\mongodb --bind_ip 127.0.0.1 --port 27017 --auth
   ```
   (On Windows, `mongod.exe` is usually at `%LOCALAPPDATA%\MongoDB\bin\mongod.exe`.)

3. Before enabling `--auth` for the first time, create the two database users:
   ```
   python tools/setup_mongo.py
   ```
   This generates random passwords and writes `.env` (gitignored) with `MONGO_READ_URI` and `MONGO_ADMIN_URI`.

4. Load the organisations into MongoDB:
   ```
   python tools/seed.py
   ```

5. Start the dashboard server:
   ```
   python server.py
   ```

6. Open **http://127.0.0.1:8000**

## MongoDB access rights

| User | Permission | Used by |
| --- | --- | --- |
| `dashboard_reader` | **Read only** on `ai_safety_institutes` | The dashboard server (`server.py`) |
| `dashboard_admin` | Write access | Only `tools/seed.py` when loading data |

Credentials stay in `.env`, are excluded from git, and are blocked by the web server (`/.env` returns 404). The browser receives only organisation JSON from `/api/organisations` — never database credentials.

## Useful endpoints

- `http://127.0.0.1:8000/api/health` — database status and organisation count
- `http://127.0.0.1:8000/api/organisations` — all organisations as JSON
- `python tools/view_data.py` — readable terminal view of the database (read-only)

## Updating the data

1. Edit `data/source.csv` (a copy of the original dataset; the untouched download has 87 data rows).
2. If a location is new, add its country, coordinates and precision to `tools/locations.json`.
3. Rebuild the cleaned JSON and reload MongoDB:
   ```
   python tools/prepare_data.py
   python tools/seed.py
   ```

All data-cleaning rules (spelling fixes and duplicate removal) are explicit and reviewable in `tools/prepare_data.py`. The 31 internal analyst notes in the source sheet's unnamed column are not published.

## Project files

- `index.html` — dashboard UI
- `world.js` — offline SVG world map outlines
- `server.py` — local web server and read-only MongoDB API
- `institutes.json` — cleaned dataset and MongoDB seed source
- `data/source.csv` — source dataset (untouched copy)
- `tools/` — data preparation, location lookup, MongoDB setup/seed/view scripts
- `openspec/` — proposal, specs, design and task records

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to suggest improvements or corrections.
