"""Fourteenth volume. Run exact checks in a fresh interpreter with assertions enabled."""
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
    "decic14.py",
    "cert14.py",
    "pencil14.py",
    "centers14.py",
    "graded14.py",
    "contact14c.py",
    "gap14c.py",
    "first14.py",
    "count14.py",
)
for name in checks:
    print("Running", name, flush=True)
    subprocess.run([sys.executable, "-B", str(here / name)], cwd=here.parents[1], check=True)
print("Passed", len(checks), "programs.")
