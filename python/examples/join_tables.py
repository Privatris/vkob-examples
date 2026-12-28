"""Join two tables on a person without seeing who it is: the same value and key give the same fingerprint."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from vkob import call

KEY = "keep-this-key-on-your-side"  # made up for the example

orders = "nadia.ferreira@example.com ordered A-1042"
visits = "nadia.ferreira@example.com came on Monday"

a, b = (call("redact", text=t, replace="hash", key=KEY)["text"] for t in (orders, visits))
print(a)
print(b)
print("Same person:", a.split()[0] == b.split()[0])
