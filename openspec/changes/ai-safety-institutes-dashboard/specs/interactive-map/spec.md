# Spec Delta

## Purpose

Presents the AI evaluation organisations on a centred world map so users can see where they are located, open groups of organisations that share a location, and inspect each organisation's full profile.

## ADDED Requirements

### Requirement: World map with organisation markers

The dashboard SHALL display a world map centred on the globe with one plotted point for each distinct organisation location.

#### Scenario: Map loads with default data
- **WHEN** the dashboard is opened with no filters selected
- **THEN** the world map shows all 86 organisations, with markers at their city or country coordinates

#### Scenario: Multiple organisations share a location
- **WHEN** two or more organisations have the same city or country coordinates
- **THEN** the map displays a single numbered bubble showing the count instead of overlapping dots

### Requirement: Numbered bubble opens organisation list

The dashboard SHALL let the user click a numbered bubble to see the list of organisations at that location and select one of them.

#### Scenario: User clicks a numbered bubble
- **WHEN** the user clicks a numbered bubble
- **THEN** a list of the organisations at that location is displayed

#### Scenario: User selects an organisation from the list
- **WHEN** the user picks an organisation from the opened list
- **THEN** the organisation's detail card is displayed

### Requirement: Organisation detail card

The detail card SHALL show the organisation's name, organisation type, website link, geographic coverage, role in AI evaluation, evaluation type, evaluation focus areas, evaluation stage, standard frameworks used, customer/beneficiary, funding sources, known specific funders or customers, and main gaps identified.

#### Scenario: Detail card is opened
- **WHEN** a user selects an organisation
- **THEN** all populated fields listed above are shown for that organisation

#### Scenario: Country-level location caveat
- **WHEN** an organisation with location precision `country` is shown in the detail card
- **THEN** the card includes a visible note stating that the exact city is not known
