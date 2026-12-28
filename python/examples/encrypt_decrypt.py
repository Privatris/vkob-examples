"""Encrypt values with your own key, then read them again."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from vkob import call

# Made-up key for the example. Use a long random one, and keep it out of your code.
KEY = "keep-this-key-on-your-side"

hidden = call("redact", text="Write to nadia.ferreira@example.com.", replace="encrypt", key=KEY)["text"]
print(hidden)
print(call("decrypt", text=hidden, key=KEY)["text"])
