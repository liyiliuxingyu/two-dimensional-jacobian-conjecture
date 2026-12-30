"""Check 11 exact scripts and 5 Lean transcripts for volume 69."""
from hashlib import sha256
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
import sympy

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
root = here.parents[1]
os.environ.update(PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1",
                  SYMPY_GROUND_TYPES="python", PYTHONHASHSEED="0")
print("Python",platform.python_version(),"SymPy",sympy.__version__)
for file, transcript, expected in [
    ("rebuild69.py", "rebuild.log", 0),
    ("fourth69.py", "fourth.log", 0),
    ("eight69.py", "eight.log", 0),
    ("JetSigns.lean", "jetsignslean.log", 7),
    ("partpair69.py", "partpair.log", 0),
    ("double69.py", "double.log", 0),
    ("OddShift.lean", "oddshiftlean.log", 9),
    ("six69.py", "six.log", 0),
    ("dixon69.py", "dixon.log", 0),
    ("ProjectiveJet.lean", "projectivelean.log", 10),
    ("lattice69.py", "lattice.log", 0),
    ("seven69.py", "seven.log", 0),
    ("SingleEdge.lean", "singleedgelean.log", 8),
    ("long69.py", "long.log", 0),
    ("AxisOrders.lean", "axisorderslean.log", 11),
    ("contacts69.py", "contacts.log", 0),
]:
    if expected:
        source = (here / file).read_text(encoding="utf8")
        assert not re.search(r"\b(sorry|admit|axiom|unsafe|partial)\b", source)
        names = re.findall(r"^theorem (\w+)",source,re.M)
        assert len(names)==expected and len(set(names))==expected
        assert names==re.findall(r"^#print axioms (\w+)$",source,re.M)
        cmd = ["lean",here / file]
    else:
        cmd = [sys.executable,"-B",here / file]
    actual = subprocess.check_output(cmd,encoding="utf8",cwd=root)
    assert actual == (here / transcript).read_text(encoding="utf8"), transcript
    if expected:
        lines = actual.splitlines()
        assert len(lines)==expected
        for theorem,line in zip(names,lines):
            if line == f"'{Path(file).stem}.{theorem}' does not depend on any axioms":
                continue
            lead = f"'{Path(file).stem}.{theorem}' depends on axioms: ["
            assert line.startswith(lead) and line.endswith("]"), line
            assert set(line[len(lead):-1].split(", ")) <= {
                "propext", "Classical.choice", "Quot.sound"}, line
    print(transcript,sha256(actual.encode()).hexdigest(),flush=True)
print("Volume 69: 11 scripts and 45 local Lean theorems matched.")
