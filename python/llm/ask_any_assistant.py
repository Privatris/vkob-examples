"""The same idea with any assistant: replace ask() with a call to the one you use."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from vkob import SAMPLES, call


def ask(prompt):
    """Stand-in for your assistant. It only ever receives the masked text."""
    return "Reply to send:\n" + prompt


# For a PDF or a Word file, take its text first: send_file("text", path).json()["text"]
document = (SAMPLES / "message-fr.txt").read_text(encoding="utf-8")
masked = call("tokenize", text=document)
answer = ask(masked["text"])
print(call("restore", text=answer, vault=masked["vault"])["text"])
