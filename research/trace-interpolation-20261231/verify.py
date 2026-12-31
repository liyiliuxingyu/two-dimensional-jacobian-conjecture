"""Check 8 exact scripts and 5 Lean transcripts for volume 89."""
from hashlib import sha256
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
import sympy
import flint

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
root = here.parents[1]
os.environ.update(PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1",
                  SYMPY_GROUND_TYPES="python", PYTHONHASHSEED="0")
print("Python",platform.python_version(),"SymPy",sympy.__version__,"python-flint",flint.__version__)
for file, transcript, expected in [
    ("ShiftAudit.lean", "shiftauditlean.log", 8),
    ("upperwindow89.py", "upperwindow.log", 0),
    ("axisresponse89.py", "axisresponse.log", 0),
    ("AxisVariation.lean", "axisvariationlean.log", 6),
    ("polartable89.py", "polartable.log", 0),
    ("PolarBounds.lean", "polarboundslean.log", 10),
    ("exceptional89.py", "exceptional.log", 0),
    ("constantvector89.py", "constantvector.log", 0),
    ("dickson89.py", "dickson.log", 0),
    ("affineslope89.py", "affineslope.log", 0),
    ("dualcheck89.py", "dualcheck.log", 0),
    ("UniversalRows.lean", "universalrowslean.log", 11),
    ("FiberSections.lean", "fibersectionslean.log", 8),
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
print("Volume 89: 8 scripts and 43 local Lean theorems matched.")
