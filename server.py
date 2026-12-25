"""Zero-dependency static server + read-only MongoDB API for the dashboard."""

import json
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from pymongo import MongoClient
from pymongo.errors import PyMongoError

ROOT = Path(__file__).resolve().parent
DB_NAME = "ai_safety_institutes"


def load_env():
    result = {}
    env_file = ROOT / ".env"
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            if "=" in line and not line.strip().startswith("#"):
                key, value = line.split("=", 1)
                result[key.strip()] = value.strip()
    return result


ENV = load_env()
MONGO_READ_URI = ENV.get("MONGO_READ_URI", "")


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def send_json(self, status, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlparse(self.path).path
        if any(part.startswith(".") for part in path.split("/")):
            return self.send_error(404, "File not found")
        if path == "/api/organisations":
            return self.api_organisations()
        if path == "/api/health":
            return self.api_health()
        return super().do_GET()

    def connect_read_only(self):
        if not MONGO_READ_URI:
            raise RuntimeError("MONGO_READ_URI missing from .env")
        client = MongoClient(MONGO_READ_URI, serverSelectionTimeoutMS=4000)
        return client, client[DB_NAME]["organisations"]

    def api_organisations(self):
        client = None
        try:
            client, collection = self.connect_read_only()
            docs = list(collection.find({}, {"_id": 0}))
            return self.send_json(200, {
                "metadata": {
                    "source": "MongoDB: " + DB_NAME + ".organisations",
                    "organisationCount": len(docs),
                },
                "organisations": docs,
            })
        except (PyMongoError, RuntimeError) as exc:
            return self.send_json(503, {"error": "MongoDB unavailable", "detail": str(exc)})
        finally:
            if client is not None:
                client.close()

    def api_health(self):
        client = None
        try:
            client, collection = self.connect_read_only()
            count = collection.count_documents({})
            return self.send_json(200, {
                "status": "ok",
                "database": DB_NAME,
                "collection": "organisations",
                "organisationCount": count,
                "dashboardAccess": "read-only",
            })
        except (PyMongoError, RuntimeError) as exc:
            return self.send_json(503, {"status": "error", "detail": str(exc)})
        finally:
            if client is not None:
                client.close()


def main():
    port = int(os.environ.get("PORT", "8000"))
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"Dashboard running at http://127.0.0.1:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
