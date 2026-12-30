"""Check 11 exact scripts and 4 Lean transcripts for volume 70."""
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
    ("flow70.py", "flow.log", 0),
    ("bracket70.py", "bracket.log", 0),
    ("wedge70.py", "wedge.log", 0),
    ("sylvester70.py", "sylvester.log", 0),
    ("QuadraticFlow.lean", "quadraticflowlean.log", 11),
    ("power70.py", "power.log", 0),
    ("equal70.py", "equal.log", 0),
    ("WeightedContact.lean", "weightedcontactlean.log", 11),
    ("lift70.py", "lift.log", 0),
    ("fork70.py", "fork.log", 0),
    ("ForkOrders.lean", "forkorderslean.log", 12),
    ("normal70.py", "normal.log", 0),
    ("shifted70.py", "shifted.log", 0),
    ("support70.py", "support.log", 0),
    ("FourSupports.lean", "foursupportslean.log", 11),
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
print("Volume 70: 11 scripts and 45 local Lean theorems matched.")
