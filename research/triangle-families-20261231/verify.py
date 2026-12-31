"""Check 8 exact scripts and 5 Lean transcripts for volume 91."""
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
    ("triangle91.py", "triangle.log", 0),
    ("quartictri91.py", "quartictri.log", 0),
    ("TriangleTest.lean", "triangletestlean.log", 9),
    ("quintictri91.py", "quintictri.log", 0),
    ("parabolaint91.py", "parabolaint.log", 0),
    ("ParabolaIdentity.lean", "parabolaidentitylean.log", 11),
    ("findidentity91.py", "findidentity.log", 0),
    ("realbands91.py", "realbands.log", 0),
    ("MeridianSupports.lean", "meridiansupportslean.log", 8),
    ("CycleSplit.lean", "cyclesplitlean.log", 7),
    ("DescendOrbit.lean", "descendorbitlean.log", 6),
    ("jetmotion91.py", "jetmotion.log", 0),
    ("tilted91.py", "tilted.log", 0),
]:
    if expected:
        source = (here / file).read_text(encoding="utf8")
        assert not re.search(r"\b(sorry|admit|axiom|unsafe|partial)\b", source)
        names = re.findall(r"^theorem ([\w']+)",source,re.M)
        assert len(names)==expected and len(set(names))==expected
        assert names==re.findall(r"^#print axioms ([\w']+)$",source,re.M)
        cmd = ["lean","-s","65536",here / file]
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
print("Volume 91: 8 scripts and 41 local Lean theorems matched.")
