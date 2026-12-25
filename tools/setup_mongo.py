"""Create MongoDB users and .env credentials for the dashboard.

Run once while mongod is started without --auth, or with existing admin rights.
Creates:
  - dashboard_reader: read-only access to the ai_safety_institutes database
  - dashboard_admin:  admin access used only by the seed/maintenance script
"""

import secrets
import string
from pathlib import Path
from urllib.parse import quote_plus

from pymongo import MongoClient
from pymongo.errors import OperationFailure

ROOT = Path(__file__).resolve().parent.parent
ENV_FILE = ROOT / ".env"
DB_NAME = "ai_safety_institutes"
HOST = "127.0.0.1:27017"


def password():
    alphabet = string.ascii_letters + string.digits
    return "".join(secrets.choice(alphabet) for _ in range(24))


def read_env():
    result = {}
    if ENV_FILE.exists():
        for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
            if "=" in line and not line.strip().startswith("#"):
                k, v = line.split("=", 1)
                result[k.strip()] = v.strip()
    return result


def main():
    env = read_env()
    read_pw = env.get("MONGO_READ_PASSWORD") or password()
    admin_pw = env.get("MONGO_ADMIN_PASSWORD") or password()

    client = MongoClient(f"mongodb://{HOST}", serverSelectionTimeoutMS=5000)
    client.admin.command("ping")

    try:
        client.admin.command("createUser", "dashboard_admin", pwd=admin_pw, roles=["root"])
        print("Created dashboard_admin")
    except OperationFailure as exc:
        if exc.code != 51003:  # UserAlreadyExists
            raise
        print("dashboard_admin already exists (password kept from .env)")

    try:
        client[DB_NAME].command(
            "createUser",
            "dashboard_reader",
            pwd=read_pw,
            roles=[{"role": "read", "db": DB_NAME}],
        )
        print("Created dashboard_reader with read-only role on", DB_NAME)
    except OperationFailure as exc:
        if exc.code != 51003:
            raise
        print("dashboard_reader already exists (password kept from .env)")

    read_uri = f"mongodb://dashboard_reader:{quote_plus(read_pw)}@{HOST}/{DB_NAME}?authSource={DB_NAME}"
    admin_uri = f"mongodb://dashboard_admin:{quote_plus(admin_pw)}@{HOST}/admin?authSource=admin"
    ENV_FILE.write_text(
        "# Local MongoDB credentials - do not share or commit this file.\n"
        f"MONGO_READ_URI={read_uri}\n"
        f"MONGO_ADMIN_URI={admin_uri}\n",
        encoding="utf-8",
    )
    print("Wrote", ENV_FILE)
    client.close()


if __name__ == "__main__":
    main()
