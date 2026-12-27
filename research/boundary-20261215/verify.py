"""Run the eighth volume's exact checks from any working directory."""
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
for name in ("audit8.py", "cable8.py", "transfer8.py", "bend8.py",
             "six8.py", "two8.py", "model8.py", "next8.py", "weighted8.py", "ninth8.py", "fourth8.py", "bridge8.py",
             "residual8.py", "reciprocal8.py", "power8.py"):
    print("Running", name, flush=True)
    subprocess.run([sys.executable, "-B", str(here/name)], cwd=here.parents[1], check=True)
print("Quick checks passed. Run lift8.py separately for native tests.")
