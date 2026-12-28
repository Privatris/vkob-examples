"""Choose what to look for: some types, a ready list, values to leave alone, a minimum score."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from vkob import call

TEXT = ("Nadia Ferreira paid with 4111 1111 1111 1111. "
        "Write to support@example.com or nadia.ferreira@example.com.")

print("Only cards:     ", call("redact", text=TEXT, labels=["payment_card"])["text"])
print("PCI list:       ", call("redact", text=TEXT, profile="pci")["text"])
print("Allowed address:", call("redact", text=TEXT, allow=["support@example.com"])["text"])
print("Minimum score:  ", call("redact", text=TEXT, min_score={"default": 0.5, "person_name": 0.8})["text"])

# Types: https://vkob.com/docs/entities  Lists: https://vkob.com/docs/choose
