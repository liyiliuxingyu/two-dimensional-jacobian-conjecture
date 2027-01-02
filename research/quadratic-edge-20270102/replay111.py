"""Run volume 111. Use --previous for the native chain of volumes 10 through 110."""
import argparse
from hashlib import sha256
import os
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

args = argparse.ArgumentParser()
args.add_argument("--previous",action="store_true",
                  help="rerun the default historical chain of volumes 10 through 110")
options = args.parse_args()
here = Path(__file__).resolve().parent
prev = here.parent / "mixed-primitives-20270102"
os.environ.update(PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1",
                  SYMPY_GROUND_TYPES="python", PYTHONHASHSEED="0")

def check(folder, log, script, *extra):
    output = subprocess.check_output([sys.executable, "-B", script, *extra],
                                     cwd=here.parents[1],encoding="utf8")
    assert output==(folder/log).read_text(encoding="utf8"), log
    print(folder.name,log,sha256(output.encode()).hexdigest(),flush=True)

if options.previous:
    # Expected digests are from the separately verified volume 110 records.
    check(here,"previous.expected",prev/"replay110.py","--previous")
check(here,"verify.log",here/"verify.py")
print("Exact transcript checks passed.")
