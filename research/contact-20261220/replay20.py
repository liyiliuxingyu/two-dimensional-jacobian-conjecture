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
prev = here.parent / 'square-20261219'
parser = argparse.ArgumentParser()
parser.add_argument("--previous", action="store_true", help="also run volumes ten through nineteen")
parser.add_argument("--large", action="store_true", help="also repeat the r=8 block matrix test")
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


if args.large:
    check(here, "large.log", python + [here / "blocks20.py"])
if args.previous:
    check(here, "previous.log", python + [prev / "replay19.py","--previous"])
check(here, "verify.log", python + [here / "verify.py"])
check(here, "symmetry.log", python + [here / "symmetry20.py"])
check(here, "lean.log", ["lean",here / "Contacts.lean"])
print("Exact transcript checks passed.")
