"""Replace values with tokens, then put them back in another text."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from vkob import call

masked = call("tokenize", text="Write to nadia.ferreira@example.com or call 902-555-0147.")
print("Masked:  ", masked["text"])

# The vault holds the real values: keep it on your side, never send it with the masked text.
answer = "Noted. " + masked["text"]
print("Restored:", call("restore", text=answer, vault=masked["vault"])["text"])
