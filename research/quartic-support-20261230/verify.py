"""Check 7 exact scripts and 5 Lean transcripts for volume 71."""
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
    ("QuarticContact.lean", "quarticcontactlean.log", 15),
    ("profiles71.py", "profiles.log", 0),
    ("AxisResidue.lean", "axisresiduelean.log", 14),
    ("differential71.py", "differential.log", 0),
    ("projection71.py", "projection.log", 0),
    ("NormProjection.lean", "normprojectionlean.log", 12),
    ("fifthray71.py", "fifthray.log", 0),
    ("FiniteDirections.lean", "finitedirectionslean.log", 12),
    ("companion71.py", "companion.log", 0),
    ("ShiftSeparation.lean", "shiftseparationlean.log", 14),
    ("oddcheck71.py", "oddcheck.log", 0),
    ("prime71.py", "prime.log", 0),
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
print("Volume 71: 7 scripts and 67 local Lean theorems matched.")
