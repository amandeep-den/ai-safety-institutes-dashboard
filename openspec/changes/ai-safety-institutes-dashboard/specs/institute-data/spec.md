# Spec Delta

## Purpose

Provides a clean, consistent organisation dataset with country and map coordinates derived from the user's CSV, so the dashboard can plot and filter every organisation reliably.

## ADDED Requirements

### Requirement: Complete organisation records

The dataset SHALL contain exactly 86 organisation records derived from the 87 rows of the source CSV after deduplication, with one record per organisation and the original CSV left unmodified.

#### Scenario: Source CSV is processed
- **WHEN** the source CSV `AI Safety Institutes - Sheet1.csv` is processed
- **THEN** the dashboard dataset contains one record per organisation, excluding the duplicate `OWASP GenAI Security Project` Standards Body row and retaining its Non-profit row

#### Scenario: Internal notes are excluded
- **WHEN** the dataset is generated
- **THEN** the unnamed trailing column of internal analyst notes is omitted from all dashboard-visible fields

### Requirement: Consistent category values

Category fields SHALL use normalised values so that spelling variants do not create duplicate dropdown options or split filter matches.

#### Scenario: Spelling variants are normalised
- **WHEN** a source value contains a known spelling variant such as `Governemnt`, `Research Institutte`, `Multilateral Organusation`, `Policy Orgainsation`, `Genral Public`, `Reserach Grants`, `Election Itegrity`, `Envoironmental Impact`, `Accessbility`, `Evaluation standards`, or `Incident investigation`
- **THEN** the dataset stores the corrected canonical value and trims leading and trailing whitespace

#### Scenario: Multi-value fields are split consistently
- **WHEN** a source field contains comma-separated values
- **THEN** the dataset preserves each distinct value as a separate selectable tag for filtering and display

### Requirement: Country and map coordinates

Each organisation record SHALL include a country, latitude, longitude, and a location precision indicator of `city` or `country`.

#### Scenario: City is known
- **WHEN** an organisation's location names a city and country
- **THEN** the record stores that country, coordinates for that city, and location precision `city`

#### Scenario: City is not known
- **WHEN** an organisation's location gives only a country, is distributed or global with a country, or is a non-city address
- **THEN** the record stores coordinates for the country's approximate centre and location precision `country`

#### Scenario: Location is blank
- **WHEN** Humane Intelligence is processed with a blank location
- **THEN** the record stores country `USA`, approximate US centre coordinates, and location precision `country`
