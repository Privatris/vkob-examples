"""A small client for the Vkob API, shared by the examples. Copy it into your project if it helps."""
import json
import os
import time
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env")
URL = os.environ.get("VKOB_URL", "https://portal.vkob.com")
SAMPLES = Path(__file__).resolve().parent.parent / "samples"

# Vkob recognises PDF, Office files and pictures from their content. These need their type.
TYPES = {".csv": "text/csv", ".json": "application/json", ".xml": "application/xml",
         ".html": "text/html", ".eml": "message/rfc822"}


class VkobError(Exception):
    def __init__(self, status, code, message):
        super().__init__(f"{status} {code}: {message}")
        self.status, self.code = status, code


def _send(route, headers, data, tries=4):
    key = os.environ.get("VKOB_KEY")
    if not key:
        raise SystemExit("VKOB_KEY is not set. Copy .env.example to .env and paste your key.")
    for n in range(1, tries + 1):
        r = requests.post(f"{URL}/v1/{route}", data=data, timeout=120,
                          headers={"Authorization": f"Bearer {key}", **headers})
        if r.ok:
            return r
        # Busy, or too many requests this minute: the answer says how long to wait.
        # The daily limit has no Retry-After, so the program stops at once.
        wait = r.headers.get("Retry-After")
        if not wait or n == tries:
            try:
                error = r.json()["error"]
            except (ValueError, KeyError):
                error = {"code": "http_error", "message": r.reason}
            raise VkobError(r.status_code, error["code"], error["message"])
        time.sleep(int(wait))


def call(route, **body):
    """Send a text: call("redact", text="...", replace="number")."""
    return _send(route, {"Content-Type": "application/json"}, json.dumps(body)).json()


def send_file(route, path, **options):
    """Send a file: send_file("redact", "clients.csv", replace="fake"). Returns the response."""
    path = Path(path)
    headers = {"Content-Type": TYPES.get(path.suffix.lower(), "application/octet-stream")}
    if options:
        headers["X-VKOB-Options"] = json.dumps(options)  # plain ASCII, as a header needs
    return _send(f"file/{route}", headers, path.read_bytes())
