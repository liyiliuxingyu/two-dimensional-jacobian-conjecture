"""Twelfth volume. Run exact checks in a fresh interpreter with assertions enabled."""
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
    "review12.py",
    "ends12.py",
    "multiple12.py",
    "plane12.py",
    "term12.py",
    "free12.py",
    "quartic12.py",
    "slope12.py",
    "rescue12.py",
    "laurent12.py",
    "last12.py",
    "table12.py",
    "fan12.py",
)
for name in checks:
    print("Running", name, flush=True)
    subprocess.run([sys.executable, "-B", str(here / name)], cwd=here.parents[1], check=True)
print("Passed", len(checks), "programs.")
