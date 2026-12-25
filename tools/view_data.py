"""View the MongoDB data using the read-only dashboard account.

Examples (run from the dashboard folder):
  python tools/view_data.py                    # summary + first 5 records
  python tools/view_data.py --all              # print all 86 records
  python tools/view_data.py --country USA      # filter by country
  python tools/view_data.py --name METR        # search organisation name
  python tools/view_data.py --type Government  # filter by organisation type
"""

import argparse
import json
from collections import Counter
from pathlib import Path

from pymongo import MongoClient

ROOT = Path(__file__).resolve().parent.parent
DB_NAME = "ai_safety_institutes"


def load_env():
    result = {}
    env_file = ROOT / ".env"
    for line in env_file.read_text(encoding="utf-8").splitlines():
        if "=" in line and not line.strip().startswith("#"):
            key, value = line.split("=", 1)
            result[key.strip()] = value.strip()
    return result


def main():
    parser = argparse.ArgumentParser(description="View dashboard data from MongoDB (read-only).")
    parser.add_argument("--all", action="store_true", help="print every organisation")
    parser.add_argument("--country", help="filter by country, e.g. USA")
    parser.add_argument("--type", dest="org_type", help="filter by organisation type, e.g. Government")
    parser.add_argument("--name", help="case-insensitive search in organisation name")
    args = parser.parse_args()

    query = {}
    if args.country:
        query["country"] = args.country
    if args.org_type:
        query["organisationType"] = args.org_type
    if args.name:
        query["name"] = {"$regex": args.name, "$options": "i"}

    uri = load_env()["MONGO_READ_URI"]
    with MongoClient(uri, serverSelectionTimeoutMS=5000) as client:
        docs = list(client[DB_NAME]["organisations"].find(query, {"_id": 0}))

    print(f"Matched {len(docs)} organisation(s) in {DB_NAME}.organisations\n")
    if args.all:
        for doc in docs:
            print(json.dumps(doc, ensure_ascii=False))
    else:
        for doc in docs[:5]:
            print(f"- {doc['name']} | {doc['country']} | {doc['location']} | {doc.get('organisationType')}")
        if len(docs) > 5:
            print(f"\n... {len(docs) - 5} more. Use --all to print every record.")

    if not any([args.all, args.country, args.org_type, args.name]):
        with MongoClient(uri, serverSelectionTimeoutMS=5000) as client:
            all_docs = list(client[DB_NAME]["organisations"].find({}, {"country": 1}))
        print("\nOrganisations by country:")
        for country, count in Counter(d["country"] for d in all_docs).most_common():
            print(f"  {country}: {count}")


if __name__ == "__main__":
    main()
