"""Thirteenth volume. Run exact checks in a fresh interpreter with assertions enabled."""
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
    "sections13.py",
    "fourth13.py",
    "mixed13.py",
    "plane13.py",
    "dual13.py",
    "quadric13.py",
    "norm13.py",
    "twoarms13.py",
    "lattice13.py",
    "sextic13.py",
    "cubic13.py",
    "rank13.py",
    "travel13.py",
    "odd13.py",
    "cross13.py",
    "weight13.py",
    "count13.py",
)
for name in checks:
    print("Running", name, flush=True)
    subprocess.run([sys.executable, "-B", str(here / name)], cwd=here.parents[1], check=True)
print("Passed", len(checks), "programs.")
