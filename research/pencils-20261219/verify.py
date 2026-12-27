"""Sixteenth volume. Run exact checks in a fresh interpreter with assertions enabled."""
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
    "audit16.py",
    "general16.py",
    "more16.py",
    "zero16.py",
    "other16.py",
    "b4sixteen.py",
    "hermite16.py",
    "axes16.py",
    "jets16.py",
    "secondcheck16.py",
    "r29extra16.py",
    "r9many16.py",
    "linear16.py",
    "sixpairs16.py",
    "last16.py",
    "count16.py",
    "six16.py",
)
for name in checks:
    print("Running", name, flush=True)
    subprocess.run([sys.executable, "-B", str(here / name)], cwd=here.parents[1], check=True)
print("Passed", len(checks), "programs.")
