"""Run the ninth volume's exact checks from any working directory."""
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
for name in ("genus9.py", "nine9.py", "more9.py", "star9.py", "lattice9.py",
             "thirteen9.py", "five9.py", "crown9.py", "pair9.py", "bridge9.py", "disc9.py", "extra9.py", "fork9.py", "fifthb9.py", "negative9.py", "fifthd9.py", "remaining9.py", "many9.py", "even9.py", "verify_rows9.py"):
    print("Running", name, flush=True)
    args = ["6", "7", "8"] if name == "verify_rows9.py" else []
    subprocess.run([sys.executable, "-B", str(here/name), *args], cwd=here.parents[1], check=True)
print("Quick checks passed. Run verify_rows9.py 9 separately.")
