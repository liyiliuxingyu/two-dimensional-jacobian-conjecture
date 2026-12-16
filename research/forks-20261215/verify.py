"""Fifteenth volume. Run exact checks in a fresh interpreter with assertions enabled."""
from pathlib import Path
import platform
import subprocess
import sys
import sympy
import mpmath
import flint

if not __debug__:
    raise RuntimeError("Assertions are required")

here = Path(__file__).resolve().parent
print("Python", platform.python_version(), "SymPy", sympy.__version__,
      "mpmath", mpmath.__version__, "python-flint", flint.__version__, flush=True)
checks = (
    "polar15.py",
    "first15.py",
    "jet15.py",
    "even15.py",
    "ruling15.py",
    "initial15.py",
    "extra15.py",
    "conic15.py",
    "grid15.py",
    "three15.py",
    "rankfour15.py",
    "oddreview15.py",
    "second15.py",
    "field15.py",
    "zero15.py",
    "quarter15.py",
    "rankthree15.py",
    "count15.py",
)
for name in checks:
    print("Running", name, flush=True)
    subprocess.run([sys.executable, "-B", str(here / name)], cwd=here.parents[1], check=True)
print("Passed", len(checks), "programs.")
