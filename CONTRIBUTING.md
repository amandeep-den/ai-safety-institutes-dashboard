# Contributing & Feedback

Thanks for helping improve this dashboard. You do not need to write code to contribute.

## Ways to give feedback

- **Open an issue** for a bug, a confusing filter, or a UI idea.
- **Report a data correction**: include the organisation name, the field that is wrong, the corrected value, and a source link if you have one.
- **Suggest a new organisation**: include the fields from `data/source.csv` (name, type, website, location, country, coverage, role, evaluation type, focus areas, stage, frameworks, beneficiaries, funding, partners, and main gaps) and a source link.
- **Pull requests** are welcome for small, focused improvements.

## Before you start

- Do not commit `.env` or anything under `data/mongodb/` — they contain local credentials and database files.
- The original dataset is in `data/source.csv`; spelling fixes and duplicate removal live in `tools/prepare_data.py`. Please make changes there rather than hand-editing `institutes.json`, so they remain reproducible.
- If a new location is added, add its coordinates to `tools/locations.json`.
- After data changes, run `python tools/prepare_data.py` and `python tools/seed.py`.

## Local setup

See [README.md](README.md) for the step-by-step setup.
