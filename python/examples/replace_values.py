"""The ways to replace a value."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from vkob import call

TEXT = "Nadia Ferreira (nadia.ferreira@example.com) paid with 4111 1111 1111 1111."

for way in ("label", "number", "mask", "fake", "remove"):
    print(f"{way:<8}", call("redact", text=TEXT, replace=way)["text"])

# One way for each type, and "default" for the others
mixed = {"default": "label", "email": "fake", "payment_card": {"as": "mask", "keep_last": 4}}
print("mixed   ", call("redact", text=TEXT, replace=mixed, locale="en_CA")["text"])
