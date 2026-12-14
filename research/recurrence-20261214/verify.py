"""Run the seventh volume's exact checks from any working directory."""
from pathlib import Path
import platform
import subprocess
import sys
import numpy
import sympy

if not __debug__:
    raise RuntimeError("Assertions are required")

here = Path(__file__).resolve().parent
print("Python", platform.python_version(), "SymPy", sympy.__version__,
      "NumPy", numpy.__version__, flush=True)
for name in ("direct7.py", "abel7.py", "strict7.py", "checkgeo7.py", "braid7.py",
             "link7.py", "checklink7.py", "checkbend7.py", "checkbend_extra7.py"):
    print("Running", name, flush=True)
    subprocess.run([sys.executable, "-B", str(here/name)], cwd=here.parents[1], check=True)
print("Quick checks passed. Run pivot7.py separately for the large minors.")
