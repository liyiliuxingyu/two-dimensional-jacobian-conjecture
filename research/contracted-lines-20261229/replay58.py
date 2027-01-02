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
prev = here.parent / 'projection-gap-20261228'
sync = here.parent / 'synchronized-blocks-20261227'
shear = here.parent / 'affine-sections-20261227'
lines = here.parent / 'lines-20261221'
single = here.parent / 'single-20261221'
six = here.parent / 'six-20261221'
matrices = here.parent / 'vertical-20261220'
blocks = here.parent / 'contact-20261220'
parser = argparse.ArgumentParser()
parser.add_argument("--previous", action="store_true", help="also run volumes ten through fifty-seven")
parser.add_argument("--large", action="store_true", help="also repeat the r=8 block matrix test")
parser.add_argument("--matrix", action="store_true", help="recompute both weight 47 matrices")
parser.add_argument("--eight", action="store_true", help="also run G851, n=8")
parser.add_argument("--seven", action="store_true", help="also run G855, r=7")
parser.add_argument("--quartic", action="store_true", help="also run G922, N=8 (long)")
parser.add_argument("--direct", action="store_true", help="G947 polynomial determinant, 35 columns")
parser.add_argument("--eliminate", action="store_true", help="G974 polynomial elimination, 55 columns (long)")
parser.add_argument("--isolate", action="store_true", help="G996 row normalization over Z[m] (long)")
parser.add_argument("--extended", action="store_true", help="also repeat the shear certificate r=41..128")
parser.add_argument("--independent", action="store_true", help="recheck all G2705 prime witnesses in scalar arithmetic")
parser.add_argument("--tenmillion", action="store_true", help="recompute G2721 through K=10000000")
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


if args.tenmillion:
    check(sync, "higherbig.log", python + [sync / "higher54.py","--bound","10000000"])
if args.independent:
    check(sync, "independent.log", python + [sync / "inequalities54.py","--full"])
    check(sync, "auditpairs.log", python + [sync / "auditpairs54.py"])
if args.matrix:
    for name in ("rank","border"):
        check(matrices, name+"large.log", python + [matrices / (name+"28.py"),"--large"])
if args.large:
    check(blocks, "large.log", python + [blocks / "blocks20.py"])
if args.eight:
    check(six, "gradedlarge.log", python + [six / "graded34.py","--large"])
if args.seven:
    check(six, "triplelarge.log", python + [six / "triplelarge34.py"])
if args.quartic:
    check(single, "quarticlarge.log", python + [single / "quartic35.py","--large"])
if args.direct:
    check(lines, "direct.log", python + [lines / "direct36.py"])
if args.eliminate:
    check(lines, "curved.log", python + [lines / "curved36.py"])
if args.isolate:
    check(lines, "isolate.log", python + [lines / "isolate36.py"])
if args.extended:
    check(shear, "extended.log", python + [shear / "shear53.py","--first","41","--last","128"])
if args.previous:
    check(here, "previous.log", python + [prev / "replay57.py","--previous"])
check(here, "verify.log", python + [here / "verify.py"])
check(here, "lean.log", ["lean",here / "ContractedLines.lean"])
check(here, "blockslean.log", ["lean",here / "BlockBounds.lean"])
print("Exact transcript checks passed.")
