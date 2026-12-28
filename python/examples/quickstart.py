"""Mask a text."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from vkob import call

print(call("redact", text="Hi, Nadia Ferreira here. Call me at 902-555-0147.")["text"])
