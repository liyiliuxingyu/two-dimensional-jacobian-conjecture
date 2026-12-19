"""Re-run the checks and compare against committed output. Run from repo root.
Use the pinned versions and a LEAN_PATH providing the matching Mathlib.
"""
import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
prev = here.parent / 'triples-20261215'
parser = argparse.ArgumentParser()
parser.add_argument("--previous", action="store_true", help="also run volumes ten through fourteen")
args = parser.parse_args()
os.environ["PYTHONUTF8"] = "1"
os.environ["SYMPY_GROUND_TYPES"] = "python"
python = [sys.executable, "-B"]


def check(folder, log, cmd):
    expected = (folder / log).read_text(encoding="utf8")
    actual = subprocess.check_output(cmd, cwd=here.parents[1], encoding="utf8")
    if actual != expected:
        import difflib
        sys.stderr.writelines(difflib.unified_diff(expected.splitlines(True),
                                                  actual.splitlines(True)))
        raise AssertionError(log)
    print(folder.name, log, hashlib.sha256(actual.encode()).hexdigest(), flush=True)
    return actual


check(here, "verify.log", python + [here / "verify.py"])
check(here, "lean.log", ["lean",here / "Forks.lean"])
if args.previous:
    check(here, "previous.log", python + [prev / "replay14.py","--previous"])
    check(prev, "pairs.log", python + [prev / "pairs14.py"])
print("Exact transcript checks passed.")
