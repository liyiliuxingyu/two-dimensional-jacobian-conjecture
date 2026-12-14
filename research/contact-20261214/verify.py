"""Recheck the supplementary calculations without touching the original volume."""
from pathlib import Path
import platform
import subprocess
import sys
import mpmath
import numpy
import sympy

if not __debug__:
    raise RuntimeError("Assertions are required")
here = Path(__file__).resolve().parent
print("Python", platform.python_version(), "SymPy", sympy.__version__,
      "NumPy", numpy.__version__, "mpmath", mpmath.__version__, flush=True)
for name in ("audit.py", "verify_m2.py", "general.py", "realize.py", "companions_extra.py"):
    print("Running", name, flush=True)
    subprocess.run([sys.executable, "-B", str(here / name)], cwd=here.parents[1], check=True)
print("Supplementary calculations complete.")
