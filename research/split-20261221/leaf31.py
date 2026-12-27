"""Independent, shallow transcript check of volume 19 (Python, Lean and parent).
Run at repository root. The --one-thread option only changes FLINT's thread
count in the quintic test. All coefficients, degrees and tests are unchanged.
"""
import argparse
from hashlib import sha256
import difflib
import os
from pathlib import Path
import platform
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[2]
folder = root/"research"/"square-20261219"
following = root/"research"/"contact-20261220"
os.environ.update(PYTHONUTF8="1", SYMPY_GROUND_TYPES="python")
names = "cubic determinant late delta fixed surface quintic projection terminal contact".split()
args = argparse.ArgumentParser()
args.add_argument("--one-thread", action="store_true")
args.add_argument("--quintic-only", action="store_true")
options = args.parse_args()

def digest(s):
    return sha256(s.encode("utf8")).hexdigest()

def match(path, s):
    expected = path.read_text(encoding="utf8")
    if s != expected:
        sys.stderr.writelines(difflib.unified_diff(expected.splitlines(True),
                                                   s.splitlines(True)))
        raise AssertionError(path)
    return f"{path.name} {digest(s)}\n"

def execute(*argv):
    return subprocess.check_output(argv, encoding="utf8", cwd=root)

def run(name):
    program = folder/(name+"19.py")
    if name == "quintic" and options.one_thread:
        src = program.read_text(encoding="utf8")
        assert src.count("ctx.threads=4") == 1
        code = ("import sys\nsys.path.insert(0,"+repr(str(folder))+")\n"
                +src.replace("ctx.threads=4", "ctx.threads=1"))
        s = execute(sys.executable, "-B", "-c", code)
    else:
        s = execute(sys.executable, "-B", program)
    line = match(folder/(name+".log"), s)
    print(line, end="", flush=True)
    return line

if options.quintic_only:
    run("quintic")
    sys.exit()

import sympy
import mpmath
import flint
header = (f"Python {platform.python_version()} SymPy {sympy.__version__} "
          f"mpmath {mpmath.__version__} python-flint {flint.__version__}\n")
print(header, end="", flush=True)
# Start with the memory-sensitive rank checks. Reconstruct the transcript
# in the exact verify.py order, independently of the order of execution.
results = {key: run(key) for key in ["quintic","fixed"]+[n for n in names
                                                 if n not in ("quintic","fixed")]}
verify = header+"".join(results[key] for key in names)+f"Passed {len(names)} programs.\n"
mark1 = match(folder/"verify.log", verify)
mark2 = match(folder/"lean.log", execute("lean", folder/"Squares.lean"))
print(mark1+mark2, end="", flush=True)
old = (folder/"previous.log").read_text(encoding="utf8")
full = "".join(folder.name+" "+s for s in
               [f"previous.log {digest(old)}\n", mark1, mark2])+"Exact transcript checks passed.\n"
match(following/"previous.log", full)
print("Matched 19", digest(full))
print("All requested segments matched.")
