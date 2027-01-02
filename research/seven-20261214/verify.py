"""Run the fourth volume's exact checks from any working directory."""
from pathlib import Path
import platform
import subprocess
import sys
import mpmath
import sympy

if not __debug__:
    raise RuntimeError("Assertions are required")

here = Path(__file__).resolve().parent
print("Python", platform.python_version(), "SymPy", sympy.__version__,
      "mpmath", mpmath.__version__, flush=True)
for name in ("seven.py", "tree_audit4.py", "high4.py", "four4.py", "immersed4.py", "obstruction4.py", "binary4.py", "passport4.py", "eight4.py", "g22check4.py", "pair4.py", "pair31.py"):
    print("Running", name, flush=True)
    subprocess.run([sys.executable, "-B", str(here/name)], cwd=here.parents[1], check=True)
print("All calculation scripts passed.")
