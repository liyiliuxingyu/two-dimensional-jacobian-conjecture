"""Check 5 exact scripts and 5 Lean transcripts for volume 90."""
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
    ("fourdet90.py", "fourdet.log", 0),
    ("CriticalMinors.lean", "criticalminorslean.log", 10),
    ("opposite90.py", "opposite.log", 0),
    ("OppositeFibers.lean", "oppositefiberslean.log", 11),
    ("sixrows90.py", "sixrows.log", 0),
    ("VectorSeparation.lean", "vectorseparationlean.log", 13),
    ("shortgcd90.py", "shortgcd.log", 0),
    ("ShortDerivative.lean", "shortderivativelean.log", 9),
    ("dualcurve90.py", "dualcurve.log", 0),
    ("DualBudget.lean", "dualbudgetlean.log", 9),
]:
    if expected:
        source = (here / file).read_text(encoding="utf8")
        assert not re.search(r"\b(sorry|admit|axiom|unsafe|partial)\b", source)
        names = re.findall(r"^theorem ([\w']+)",source,re.M)
        assert len(names)==expected and len(set(names))==expected
        assert names==re.findall(r"^#print axioms ([\w']+)$",source,re.M)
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
print("Volume 90: 5 scripts and 52 local Lean theorems matched.")
