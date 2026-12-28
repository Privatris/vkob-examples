"""Mask a log file, many lines in one request: one request a line would reach the limit of 60 a minute."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from vkob import SAMPLES, call

path = Path(sys.argv[1]) if len(sys.argv) > 1 else SAMPLES / "server.log"
SIZE = 9000

batch = ""
for line in path.read_text(encoding="utf-8").splitlines(keepends=True):
    if batch and len(batch) + len(line) > SIZE:
        print(call("redact", text=batch)["text"], end="")
        batch = ""
    batch += line
if batch.strip():
    print(call("redact", text=batch)["text"], end="")
