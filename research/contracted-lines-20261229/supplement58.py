"""Additional checks G3289--3327 and the historical transcript digests."""
from hashlib import sha256
import os
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
os.environ.update(PYTHONUTF8="1", SYMPY_GROUND_TYPES="python")
python = [sys.executable, "-B"]
for name in ("links58.py", "auditpower.py"):
    subprocess.check_call(python+[here / name], cwd=here.parents[1])
for cmd, name in [
    (python+[here / "fourterms58.py"], "fourterms.log"),
    (["lean",here / "FourTerms.lean"], "fourlean.log"),
]:
    text = subprocess.check_output(cmd, encoding="utf8", cwd=here.parents[1])
    assert (here / name).read_text(encoding="utf8") == text, name
    print(name, sha256(text.encode("utf8")).hexdigest(), flush=True)
print("Supplementary transcripts match.")
