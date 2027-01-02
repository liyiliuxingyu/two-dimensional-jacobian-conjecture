"""Check 8 exact scripts and 6 Lean transcripts for volume 88."""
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
    ("FirstDeviation.lean", "firstdeviationlean.log", 6),
    ("firstdeviation88.py", "firstdeviation.log", 0),
    ("HighMarker.lean", "highmarkerlean.log", 8),
    ("highmarker88.py", "highmarker.log", 0),
    ("BackCheck.lean", "backchecklean.log", 6),
    ("quartictrace88.py", "quartictrace.log", 0),
    ("lineargraph88.py", "lineargraph.log", 0),
    ("elliptictrace88.py", "elliptictrace.log", 0),
    ("CubicGraph.lean", "cubicgraphlean.log", 8),
    ("residuecheck88.py", "residuecheck.log", 0),
    ("EllipticTrace.lean", "elliptictracelean.log", 8),
    ("smallmodels88.py", "smallmodels.log", 0),
    ("DegreeMonoid.lean", "degreemonoidlean.log", 8),
    ("sevennodes88.py", "sevennodes.log", 0),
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
print("Volume 88: 8 scripts and 44 local Lean theorems matched.")
