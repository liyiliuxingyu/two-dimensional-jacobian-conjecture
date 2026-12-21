"""Recompute and compare individual transcripts, using the pinned environment."""
from pathlib import Path
from hashlib import sha256
import difflib
import os
import platform
import subprocess
import sys
import sympy
import mpmath
import flint
import numpy

if not __debug__:
    raise RuntimeError("Enable assertions")
base=Path(__file__).resolve().parent
os.environ["PYTHONUTF8"]="1"
os.environ["SYMPY_GROUND_TYPES"]="python"
checks=("periods","relations","audit","weight","unequal","binary","small","jets",
        "rebuild","forwardC","axis","ends","cross","mirror","taylor")
print("Python",platform.python_version(),"SymPy",sympy.__version__,
      "mpmath",mpmath.__version__,"python-flint",flint.__version__,"numpy",numpy.__version__,flush=True)
for name in checks:
    program=base/(name+"36.py")
    log=base/("forwardcurve.log" if name=="forwardC" else name+".log")
    expected=log.read_text(encoding="utf8")
    actual=subprocess.check_output([sys.executable,"-B",program],cwd=base.parents[1],encoding="utf8")
    if actual!=expected:
        sys.stderr.writelines(difflib.unified_diff(expected.splitlines(True),
                                                  actual.splitlines(True)))
        raise AssertionError(log)
    print(log.name,sha256(actual.encode()).hexdigest(),flush=True)
print("Passed",len(checks),"programs.")
