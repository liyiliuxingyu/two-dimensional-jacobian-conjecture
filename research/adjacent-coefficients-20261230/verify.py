"""Check 6 exact scripts and 6 Lean transcripts for volume 77."""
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
    ("neighbor77.py", "neighbor.log", 0),
    ("PlaneCriterion.lean", "planecriterionlean.log", 23),
    ("reciprocal77.py", "reciprocal.log", 0),
    ("QuadraticChart.lean", "quadraticchartlean.log", 13),
    ("sixth77.py", "sixth.log", 0),
    ("sixthdual77.py", "sixthdual.log", 0),
    ("SixthCase.lean", "sixthcaselean.log", 8),
    ("PositiveMoments.lean", "positivemomentslean.log", 22),
    ("CutoffLimit.lean", "cutofflimitlean.log", 8),
    ("cutoff77.py", "cutoff.log", 0),
    ("ShortDrop.lean", "shortdroplean.log", 10),
    ("shortdrop77.py", "shortdrop.log", 0),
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
print("Volume 77: 6 scripts and 84 local Lean theorems matched.")
