"""Mask every file of a folder: python examples/process_folder.py FOLDER OUTPUT."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from vkob import SAMPLES, VkobError, call, send_file

source = Path(sys.argv[1]) if len(sys.argv) > 1 else SAMPLES
output = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("output")
PICTURES = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".webp", ".bmp", ".gif"}
FILES = {".pdf", ".docx", ".xlsx", ".pptx", ".csv", ".json", ".xml", ".html", ".eml"} | PICTURES
TEXTS = {".txt", ".md", ".log"}

failed = 0
for path in sorted(p for p in source.rglob("*") if p.is_file()):
    kind = path.suffix.lower()
    if kind not in FILES | TEXTS or output.resolve() in path.resolve().parents:
        continue
    target = output / path.relative_to(source)
    if kind in PICTURES:
        target = target.with_name(target.name + ".png")
    try:
        if kind in TEXTS:
            masked = call("redact", text=path.read_text(encoding="utf-8"))["text"].encode()
        else:
            masked = send_file("redact", path).content
    except VkobError as e:
        failed += 1
        print(f"NOT MASKED  {path.name}: {e}")
        if e.status in (401, 429):  # wrong key, or the limit of the day
            break
        continue
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(masked)
    print(f"masked      {path.name}")

# The name of a file may hold a person's name too: Vkob does not look at it.
sys.exit(1 if failed else 0)
