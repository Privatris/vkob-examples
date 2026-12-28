"""Count what a text or file holds, by type, without showing any value."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from collections import Counter

from vkob import SAMPLES, call, send_file

path = Path(sys.argv[1]) if len(sys.argv) > 1 else SAMPLES / "referral.docx"

if path.suffix.lower() in {".txt", ".md", ".log"}:
    found = call("detect", text=path.read_text(encoding="utf-8"))["entities"]
else:
    found = send_file("detect", path).json()["entities"]

print(f"{path.name}: {len(found)} values")
for label, count in Counter(e["label"] for e in found).most_common():
    print(f"  {count:>3}  {label}")
