"""Seed MongoDB with the cleaned organisations from institutes.json.

Uses MONGO_ADMIN_URI from .env (write-capable credentials). The dashboard itself
uses MONGO_READ_URI, which is read-only.
"""

import json
from pathlib import Path

from pymongo import ASCENDING, MongoClient

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "institutes.json"
DB_NAME = "ai_safety_institutes"


def load_env():
    result = {}
    env_file = ROOT / ".env"
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            if "=" in line and not line.strip().startswith("#"):
                k, v = line.split("=", 1)
                result[k.strip()] = v.strip()
    return result


def main():
    env = load_env()
    uri = env.get("MONGO_ADMIN_URI")
    if not uri:
        raise SystemExit("MONGO_ADMIN_URI missing from .env - run tools/setup_mongo.py first")

    payload = json.loads(DATA.read_text(encoding="utf-8"))
    organisations = payload["organisations"]

    with MongoClient(uri, serverSelectionTimeoutMS=5000) as client:
        db = client[DB_NAME]
        collection = db["organisations"]
        collection.create_index([("name", ASCENDING)], unique=True)
        collection.create_index([("country", ASCENDING)])
        collection.delete_many({})
        collection.insert_many(organisations)
        count = collection.count_documents({})
        print(f"Seeded {count} organisations into {db.name}.organisations")


if __name__ == "__main__":
    main()
