"""Keep the same token for the same value through a whole conversation."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from vkob import call

messages = [
    "Hi, my address is nadia.ferreira@example.com.",
    "Did you write to nadia.ferreira@example.com yet?",
    "You can also call 902-555-0147.",
]

vault = None
for message in messages:
    r = call("tokenize", text=message, **({"vault": vault} if vault else {}))
    vault = r["vault"]  # goes with the next message
    print(r["text"])
