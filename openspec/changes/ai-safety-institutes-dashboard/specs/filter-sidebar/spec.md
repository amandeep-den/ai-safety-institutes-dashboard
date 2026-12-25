# Spec Delta

## Purpose

Lets users narrow the world map and organisation list using eight attribute dropdowns so they can explore the AI evaluation landscape by country, organisation, type, role, evaluation method, focus area, stage, and framework.

## ADDED Requirements

### Requirement: Eight dropdown filters

The sidebar SHALL provide exactly these eight dropdown filters: Country, Organisation Name, Organisation Type, Role in AI Evaluation, Evaluation Type, Evaluation Focus Areas, Evaluation Stage, and Standard Frameworks Used.

#### Scenario: Sidebar is displayed
- **WHEN** the dashboard loads
- **THEN** the sidebar shows the eight named dropdowns, each with an "All" option selected by default

#### Scenario: Dropdown options are derived from the dataset
- **WHEN** a dropdown is opened
- **THEN** its choices are the distinct normalised values present in the corresponding dataset field

### Requirement: Filter matching semantics

Within a single dropdown, an organisation SHALL match if any one of its values in that field equals the selected value. Across different dropdowns, an organisation SHALL match only if it satisfies every non-"All" dropdown.

#### Scenario: Multi-value field matches one selected tag
- **WHEN** Evaluation Type is set to `Red teaming`
- **THEN** every organisation whose evaluation type list contains `Red teaming` matches that dropdown

#### Scenario: Multiple dropdowns combine
- **WHEN** Country is set to `USA` and Evaluation Type is set to `Red teaming`
- **THEN** only organisations that are in `USA` and have `Red teaming` in their evaluation types are shown as matches

### Requirement: Visual feedback and reset

The dashboard SHALL highlight matching map markers, fade non-matching markers, display the number of matching organisations, and offer a "Clear all" control.

#### Scenario: Filters are applied
- **WHEN** one or more dropdowns are set away from "All"
- **THEN** matching bubbles remain highlighted, non-matching bubbles fade, and the sidebar shows "Showing X of 86"

#### Scenario: Clear all is used
- **WHEN** the user activates "Clear all"
- **THEN** all eight dropdowns return to "All", all 86 organisations are highlighted, and the count returns to "Showing 86 of 86"
