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
prev = here.parent / 'six-20261221'
matrices = here.parent / 'vertical-20261220'
blocks = here.parent / 'contact-20261220'
parser = argparse.ArgumentParser()
parser.add_argument("--previous", action="store_true", help="also run volumes ten through thirty-four")
parser.add_argument("--large", action="store_true", help="also repeat the r=8 block matrix test")
parser.add_argument("--matrix", action="store_true", help="recompute both weight 47 matrices")
parser.add_argument("--eight", action="store_true", help="also run G851, n=8")
parser.add_argument("--seven", action="store_true", help="also run G855, r=7")
parser.add_argument("--quartic", action="store_true", help="also run G922, N=8 (long)")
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


if args.matrix:
    for name in ("rank","border"):
        check(matrices, name+"large.log", python + [matrices / (name+"28.py"),"--large"])
if args.large:
    check(blocks, "large.log", python + [blocks / "blocks20.py"])
if args.eight:
    check(prev, "gradedlarge.log", python + [prev / "graded34.py","--large"])
if args.seven:
    check(prev, "triplelarge.log", python + [prev / "triplelarge34.py"])
if args.quartic:
    check(here, "quarticlarge.log", python + [here / "quartic35.py","--large"])
if args.previous:
    check(here, "previous.log", python + [prev / "replay34.py","--previous"])
check(here, "verify.log", python + [here / "verify.py"])
check(here, "lean.log", ["lean",here / "Single.lean"])
print("Exact transcript checks passed.")
