"""Run the third volume's four exact checks from any working directory."""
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
for name in ("models.py", "review12.py", "adjacent.py", "global.py"):
    print("Running", name, flush=True)
    subprocess.run([sys.executable, "-B", str(here/name)], cwd=here.parents[1], check=True)
print("All four calculation scripts passed.")
