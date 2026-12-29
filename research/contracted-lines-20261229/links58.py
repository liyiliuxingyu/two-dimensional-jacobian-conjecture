"""Audit the persisted links. This does not run any historical verifier.

Use --run to require a fresh chain58.py from 10 through 57.  A stored
link is never evidence that a new child process completed successfully.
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
parser = argparse.ArgumentParser()
parser.add_argument("--run", action="store_true", help="run the segmented verifier too")
args = parser.parse_args()


def read(p):
    return p.read_text(encoding="utf8")


def sha(text):
    return hashlib.sha256(text.encode("utf8")).hexdigest()


def output(n):
    script, = here.parent.glob("*/replay" + str(n+1) + ".py")
    return read(script.parent / ("history.log" if n+1 == 53 else "previous.log"))


rows = read(here / "segments.log").splitlines()
assert len(rows) == 40
for n, row in enumerate(rows, 18):
    transcript = output(n)
    label = "native 10--18" if n == 18 else f"native {n} + checked link"
    assert row == label + " " + sha(transcript), n
    if n > 18:
        script, = here.parent.glob("*/replay" + str(n) + ".py")
        prev = "history.log" if n == 53 else "previous.log"
        assert transcript.splitlines()[0] == f"{script.parent.name} {prev} {sha(output(n-1))}"
    assert transcript.endswith("Exact transcript checks passed.\n")
print("Stored links match:", len(rows), sha(output(57)), flush=True)
if args.run:
    os.environ.update(PYTHONUTF8="1", SYMPY_GROUND_TYPES="python")
    child = subprocess.check_output([sys.executable, "-B", here / "chain58.py"],
                                    cwd=here.parents[1], encoding="utf8")
    assert [s for s in child.splitlines() if s.startswith("native ")] == rows
    assert child.endswith("End of segment 57\n" + output(57))
    print("Fresh segmented replay agrees with all recorded checks.")
