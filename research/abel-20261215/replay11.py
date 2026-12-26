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
prev = here.parent / 'seven-20261215'
parser = argparse.ArgumentParser()
parser.add_argument("--previous", action="store_true", help="also run volume ten")
parser.add_argument("--direct", action="store_true", help="also rebuild the larger n=8 matrices")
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


for folder, source in [(here, "Abel.lean"), (prev, "Jets.lean")]:
    if folder == prev and not args.previous:
        continue
    a = check(folder, "verify.log", python + [folder / "verify.py"])
    b = check(folder, "lean.log", ["lean", folder / source])
    if folder == prev:
        archive = (here / "previous.log").read_text(encoding="utf8")
        assert archive == "verify.log matched\n" + a.rstrip() + "\n\nlean.log matched\n" + b
if args.direct:
    check(here, "direct.log", python + [here / "direct11.py"])
print("Exact transcript checks passed.")
