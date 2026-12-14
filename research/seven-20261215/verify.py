"""Tenth volume. Run exact checks in a fresh interpreter with assertions enabled."""
from pathlib import Path
import platform
import subprocess
import sys
import sympy
import mpmath

if not __debug__:
    raise RuntimeError("Assertions are required")

here = Path(__file__).resolve().parent
print("Python", platform.python_version(), "SymPy", sympy.__version__,
      "mpmath", mpmath.__version__, flush=True)
checks = (
    "audit10.py",
    "bridges10.py",
    "fork10.py",
    "plane10.py",
    "beta10.py",
    "beta_check10.py",
    "gamma10.py",
    "gamma_check10.py",
    "further10.py",
    "fifth10.py",
    "tube10.py",
    "seed10.py",
    "split10.py",
    "abelcheck10.py",
    "b2root10.py",
    "ranks10.py",
)
for name in checks:
    print("Running", name, flush=True)
    subprocess.run([sys.executable, "-B", str(here / name)], cwd=here.parents[1], check=True)
print("Passed", len(checks), "programs.")
