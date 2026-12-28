"""Mask a text longer than the 10,000 characters of one request."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from vkob import call


def parts(text, size=9000):
    """Cut between paragraphs, so that a value is never split."""
    part = ""
    for paragraph in text.split("\n\n"):
        if part and len(part) + len(paragraph) > size:
            yield part
            part = ""
        part += ("\n\n" if part else "") + paragraph
    yield part


text = "\n\n".join(f"Request {n}: write to client{n % 3}@example.com." for n in range(300))

vault, done = None, []
for part in parts(text):
    r = call("tokenize", text=part, **({"vault": vault} if vault else {}))
    vault = r["vault"]
    done.append(r["text"])

masked = "\n\n".join(done)
print(len(text), "characters,", len(done), "requests,", len(vault["values"]), "different values")
print(masked[:120])
