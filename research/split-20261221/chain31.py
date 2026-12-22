"""Check the archived replay chain with bounded subprocess depth.

The default runs all ordinary checks of volumes 10 to 31. Ranges are for
isolating failures. For each n, replay both the local checks and any extra
programs in that volume's --previous path. Compare its full output against
the next volume's previous.log. No expected transcript is rewritten.
"""
import argparse
from hashlib import sha256
import difflib
import os
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
parser = argparse.ArgumentParser()
parser.add_argument("--start", type=int, choices=range(11, 32), default=11)
parser.add_argument("--end", type=int, choices=range(11, 32), default=31)
args = parser.parse_args()
if args.start > args.end:
    parser.error("check the interval")
root = Path(__file__).resolve().parents[2]
os.environ["PYTHONUTF8"] = "1"
os.environ["SYMPY_GROUND_TYPES"] = "python"
files = {}
for n in range(11, 32):
    files[n], = (root/"research").glob(f"*/replay{n}.py")

def run(prog, *options):
    return subprocess.check_output([sys.executable, "-B", prog, *options],
                                   encoding="utf8", cwd=root)

def digest(text):
    return sha256(text.encode()).hexdigest()

def compare(path, actual):
    expected = path.read_text(encoding="utf8")
    if actual != expected:
        sys.stderr.writelines(difflib.unified_diff(expected.splitlines(True),
                                                   actual.splitlines(True)))
        raise AssertionError(path)
    return f"{path.parent.name} {path.name} {digest(actual)}\n"

def check(n):
    prog = files[n]
    if n == 11:
        # Volume 11 runs volume 10 and its own historical format check.
        full = run(prog, "--previous")
    else:
        local = run(prog)
        last = "Exact transcript checks passed.\n"
        if not local.endswith(last):
            raise AssertionError(prog)
        head = local[:-len(last)]
        old = prog.parent/"previous.log"
        extra = f"{old.parent.name} {old.name} {digest(old.read_text(encoding='utf8'))}\n"
        if n == 15:
            p = files[14].parent
            extra += compare(p/"pairs.log", run(p/"pairs14.py"))
        if n == 16:
            p = files[15].parent
            extra += compare(p/"direct.log", run(p/"direct15.py"))
        full = (head+extra if n <= 18 else extra+head)+last
    if n < 31:
        compare(files[n+1].parent/"previous.log", full)
    else:
        compare(prog.parent/"replay.log", local)
    return digest(full)

failed = []
for index in range(args.start, args.end+1):
    print(f"Checking {index}", flush=True)
    try:
        print(f"Matched {index}",check(index),flush=True)
    except (subprocess.CalledProcessError, AssertionError) as exc:
        print("Mismatch", index, str(exc), file=sys.stderr, flush=True)
        failed.append(index)
if failed:
    raise RuntimeError(f"Failed volumes {failed}")
print("All requested segments matched.")
