"""List what was found in a text, with its place, type and score."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from vkob import SAMPLES, call

text = (SAMPLES / "ticket.txt").read_text(encoding="utf-8")

# The answer holds no value unless you ask for it with show_values=True.
for e in call("detect", text=text)["entities"]:
    print(f"{e['start']:>4}-{e['end']:<4} {e['label']:<16} {e['score']:.2f}  {e['name_en']}")
