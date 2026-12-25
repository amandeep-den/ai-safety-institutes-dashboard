# Proposal: World AI Safety Institutes Dashboard

## Why

There is no single interactive view of the global organisations that evaluate AI systems. The user has a curated CSV of 87 organisations (government AI safety institutes, non-profits, universities, standards bodies, companies and multilateral bodies) with roles, evaluation types, focus areas, stages, frameworks, funding and gaps. A map-first dashboard will make this landscape explorable by geography and by evaluation attributes.

## What Changes

- Create a new, standalone dashboard project in this folder (separate from the Taskly app in `Default Project`).
- Prepare a cleaned, machine-readable dataset from `AI Safety Institutes - Sheet1.csv`:
  - Keep every organisation from the 87 source rows, one record per organisation (86 unique organisations after removing the duplicate row).
  - Add a derived `country` field and approximate latitude/longitude for each organisation.
  - Fix known spelling inconsistencies so filter values do not duplicate.
  - Remove the duplicate `OWASP GenAI Security Project` row (keep the Non-profit row, drop the Standards Body row).
  - Exclude the unnamed trailing column of 31 internal analyst notes from the dashboard.
  - Keep the original CSV untouched as the source of truth.
- Build a world map centred on the globe with one dot per organisation:
  - 69 organisations with a known city are plotted at that city.
  - 18 organisations without a clear city are plotted at their country level; Humane Intelligence is placed at the US country-level point. Country-level points show an "exact city not known" note on the organisation's card.
  - Organisations sharing the same city or country point are grouped into one numbered bubble that opens a list of the organisations there when clicked.
- Add a sidebar with exactly 8 dropdown filters: Country, Organisation Name, Organisation Type, Role in AI Evaluation, Evaluation Type, Evaluation Focus Areas, Evaluation Stage, and Standard Frameworks Used.
  - Each dropdown defaults to "All" and uses "any selected tag matches" within a multi-value field.
  - Different dropdowns combine with AND.
  - Non-matching bubbles fade, matching bubbles stay highlighted, and the sidebar shows "Showing X of 86" plus a "Clear all" button.
- Show full organisation details when a user picks an organisation from a bubble: Website Link, Geographic Coverage, Customer/Beneficiary, Funding Sources, Known specific funders or customers, Main Gaps Identified, plus the location caveat where applicable.

## Capabilities

### New Capabilities

- `institute-data`: Preparation of the source CSV into a cleaned dataset with consistent category values, derived country and map coordinates, and no duplicate organisations or internal notes.
- `interactive-map`: World map rendering of organisation dots and numbered bubbles, click-to-open organisation lists and detail cards, including the "exact city not known" caveat for country-level points.
- `filter-sidebar`: Eight dropdown filters with "All" defaults, tag-match semantics, AND combination across dropdowns, faded non-matches, match count and "Clear all".

### Modified Capabilities

None (new project).

## Impact

- New standalone project folder: `C:\Users\AMANDEEP SINGH\Documents\AI Safety Institutes Dashboard`.
- Source data: `C:\Users\AMANDEEP SINGH\Downloads\AI Safety Institutes - Sheet1.csv` (read-only input; copied and cleaned into the new project).
- OpenSpec root and project-scoped OpenCode skills are initialised in the new folder.
- No changes to the Taskly app in `Default Project`.
- Dependencies: to be chosen in `design.md` with a preference for a zero-build, browser-loadable setup.
