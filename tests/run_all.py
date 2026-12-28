"""Run every example and end with an error if one failed. Needs VKOB_KEY, Node 22 and curl.

It makes about 60 requests, and its files use about 160,000 of the 200,000 characters that the free API
gives a day: run it once a day at most. The Claude example is left out, because it needs a second account.
PowerShell runs only where it is installed. Add -v to see what each example prints.
"""
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
jobs = [[sys.executable, p] for p in sorted((ROOT / "python").glob("examples/*.py"))]
jobs += [[sys.executable, ROOT / "python/llm/ask_any_assistant.py"]]
jobs += [["node", p] for p in sorted((ROOT / "javascript/examples").glob("*.js"))]
jobs += [["bash", ROOT / "curl/examples.sh"]]
if shell := shutil.which("pwsh"):
    jobs += [[shell, "-File", ROOT / "powershell/redact_text.ps1"],
             [shell, "-File", ROOT / "powershell/redact_file.ps1", "-Path", ROOT / "samples/referral.docx", "-Output", "masked.docx"]]
else:
    print("skipped powershell: pwsh is not installed")

failed = 0
with tempfile.TemporaryDirectory() as folder:  # the examples write their files here
    for job in jobs:
        if job[0] == "bash":
            time.sleep(60)  # curl and PowerShell do not wait by themselves when the limit of the minute is reached
        r = subprocess.run([str(a) for a in job], cwd=folder, capture_output=True, text=True, encoding="utf-8",
                           env=os.environ | {"PYTHONIOENCODING": "utf-8"}, check=False)
        failed += r.returncode != 0
        print("ok    " if r.returncode == 0 else "FAILED", Path(next(a for a in job if Path(a).suffix)).relative_to(ROOT))
        if r.returncode or "-v" in sys.argv:
            print(r.stdout + r.stderr)
sys.exit(1 if failed else 0)
