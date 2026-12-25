"""Prepare a cleaned institutes.json from data/source.csv.

The source CSV is never modified. Corrections are explicit and auditable:
- normalise known spelling variants in category values
- remove the duplicate OWASP GenAI Security Project Standards Body row
- exclude the unnamed trailing column of internal analyst notes
- attach country, coordinates and location precision from tools/locations.json
"""

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "data" / "source.csv"
LOCATIONS = ROOT / "tools" / "locations.json"
OUTPUT = ROOT / "institutes.json"

TYPO_FIXES = {
    "Non- profit": "Non-profit",
    "Governemnt": "Government",
    "Research Institutte": "Research Institute",
    "Multilateral Organusation": "Multilateral Organisation",
    "Policy Orgainsation": "Policy Organisation",
    "Genral Public": "General Public",
    "Reserach Grants": "Research Grants",
    "Election Itegrity": "Election Integrity",
    "Envoironmental Impact": "Environmental Impact",
    "Accessbility": "Accessibility",
    "Evaluation standards": "Evaluation standards and methodologies",
    "Incident investigation": "Incident Investigation",
}

MULTI_FIELDS = {
    "Role in AI Evaluation": "roles",
    "Evaluation Type (can select multiple)": "evaluationTypes",
    "Evaluation Focus Areas (can select multiple)": "focusAreas",
    "Evaluation Stage": "evaluationStages",
    "Standard Frameworks Used (if any)": "frameworks",
    "Customer/ Beneficiary": "beneficiaries",
    "Funding Sources": "fundingSources",
}

SINGLE_FIELDS = {
    "Organisation Name": "name",
    "Organisation Type": "organisationType",
    "Website Link": "website",
    "Location/ Headquarter": "location",
    "Geographic Coverage": "geographicCoverage",
    "Known specific funders or customers": "fundersOrCustomers",
    "Main Gaps Identified": "mainGaps",
}


def normalise(value):
    value = value.strip()
    return TYPO_FIXES.get(value, value)


def split_tags(value):
    seen = set()
    tags = []
    for part in value.split(","):
        tag = normalise(part)
        if tag and tag not in seen:
            seen.add(tag)
            tags.append(tag)
    return tags


def main():
    locations = json.loads(LOCATIONS.read_text(encoding="utf-8"))
    organisations = []
    dropped = []

    with SOURCE.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        reader.fieldnames = [h.strip() if h else "" for h in reader.fieldnames]
        for row in reader:
            name = (row["Organisation Name"] or "").strip()
            org_type = normalise(row["Organisation Type"] or "")
            # Accepted curation decision: keep the Non-profit row, remove the duplicate.
            if name == "OWASP GenAI Security Project" and org_type != "Non-profit":
                dropped.append({"name": name, "organisationType": org_type, "reason": "duplicate organisation"})
                continue

            raw_location = (row["Location/ Headquarter"] or "").strip()
            if raw_location not in locations:
                raise ValueError(f"Unmapped location: {raw_location!r} ({name})")
            place = locations[raw_location]

            record = {
                "name": name,
                "organisationType": org_type,
                "website": (row["Website Link"] or "").strip(),
                "location": raw_location,
                "country": place["country"],
                "lat": place["lat"],
                "lon": place["lon"],
                "locationPrecision": place["locationPrecision"],
                "geographicCoverage": (row["Geographic Coverage"] or "").strip(),
            }
            for source_key, target_key in MULTI_FIELDS.items():
                record[target_key] = split_tags(row.get(source_key) or "")
            for source_key, target_key in SINGLE_FIELDS.items():
                if target_key not in record:
                    record[target_key] = (row.get(source_key) or "").strip()
            organisations.append(record)

    names = [o["name"] for o in organisations]
    if len(names) != len(set(names)):
        raise ValueError("Duplicate organisation names remain in the cleaned dataset")

    payload = {
        "metadata": {
            "source": "data/source.csv",
            "sourceRows": len(organisations) + len(dropped),
            "organisationCount": len(organisations),
            "dropped": dropped,
            "locationPrecision": {
                "city": sum(1 for o in organisations if o["locationPrecision"] == "city"),
                "country": sum(1 for o in organisations if o["locationPrecision"] == "country"),
            },
        },
        "organisations": organisations,
    }
    OUTPUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {len(organisations)} organisations to {OUTPUT}")
    print("Location precision:", payload["metadata"]["locationPrecision"])
    print("Dropped:", dropped)


if __name__ == "__main__":
    main()
