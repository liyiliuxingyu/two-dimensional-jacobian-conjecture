"""Supplementary rectangle tests and, optionally, the full default checks."""
import argparse
from hashlib import sha256
import os
from pathlib import Path
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
parser = argparse.ArgumentParser()
parser.add_argument("--all", action="store_true", help="run replay58.py as well")
args = parser.parse_args()
here = Path(__file__).resolve().parent
os.environ.update(PYTHONUTF8="1", SYMPY_GROUND_TYPES="python")
python = [sys.executable, "-B"]
if args.all:
    import subprocess
    subprocess.check_call(python+[here / "replay58.py"], cwd=here.parents[1])
for cmd, name in [
    (python+[here / "powercheck58.py"], "powercheck.log"),
    (["lean",here / "PoweredRectangle.lean"], "poweredlean.log"),
]:
    text = check_output(cmd, encoding="utf8", cwd=here.parents[1])
    assert (here / name).read_text(encoding="utf8") == text, name
    print(name, sha256(text.encode("utf8")).hexdigest(), flush=True)
print("Rectangle transcripts match.")
