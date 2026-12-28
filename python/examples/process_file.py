"""Mask a file: python examples/process_file.py FILE [OUTPUT]. PDF, Office, pictures, CSV, JSON, XML, HTML, email."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from vkob import SAMPLES, send_file

source = Path(sys.argv[1]) if len(sys.argv) > 1 else SAMPLES / "referral.pdf"
output = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("output") / source.name

r = send_file("redact", source)
if source.suffix.lower() in {".jpg", ".jpeg", ".tif", ".tiff", ".webp", ".bmp", ".gif"}:
    output = output.with_suffix(".png")  # pictures come back as PNG

output.parent.mkdir(parents=True, exist_ok=True)
output.write_bytes(r.content)
print("Written:", output)

# What could not be read. Look at every masked scan or photo before you share it.
for header, value in r.headers.items():
    if header.lower().startswith("x-vkob-"):
        print(f"{header}: {value or 'none'}")
