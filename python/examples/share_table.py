"""Give a table made-up names and numbers, so that it can be shown or used in a test."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from vkob import SAMPLES, send_file

print(send_file("redact", SAMPLES / "clients.csv", replace="fake", locale="en_CA").text)
