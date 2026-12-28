"""Ask Claude about a customer message without sending it the personal data that Vkob finds."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import anthropic
from vkob import SAMPLES, call

SYSTEM = ("You write short, polite replies to customers. Words in brackets such as [EMAIL_1_C153CA] stand for "
          "real values. Copy them exactly as they are.")

masked = call("tokenize", text=(SAMPLES / "ticket.txt").read_text(encoding="utf-8"))
print("Sent to Claude:\n" + masked["text"])

# Reads ANTHROPIC_API_KEY, or the profile of `ant auth login`
response = anthropic.Anthropic().beta.messages.create(
    model="claude-opus-5-6",
    max_tokens=16000,
    system=SYSTEM,
    output_config={"effort": "low"},
    betas=["server-side-fallback-2026-07-01"],
    fallbacks="default",  # another Claude model answers if this one declines
    messages=[{"role": "user", "content": "Write a reply to this message:\n\n" + masked["text"]}],
)
if response.stop_reason != "end_turn":
    sys.exit(f"No complete answer: {response.stop_reason}")
answer = "".join(block.text for block in response.content if block.type == "text")

print("\nReply, with the real values back:\n" + call("restore", text=answer, vault=masked["vault"])["text"])
