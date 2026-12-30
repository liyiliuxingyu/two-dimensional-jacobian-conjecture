"""Check 10 exact scripts and 7 Lean transcripts for volume 76."""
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
    ("TwoDisk.lean", "twodisklean.log", 10),
    ("firstdisk76.py", "firstdisk.log", 0),
    ("TopSupport.lean", "topsupportlean.log", 9),
    ("binomial76.py", "binomial.log", 0),
    ("RatioDigits.lean", "ratiodigitslean.log", 14),
    ("topratio76.py", "topratio.log", 0),
    ("finitegap76.py", "finitegap.log", 0),
    ("Renewal.lean", "renewallean.log", 12),
    ("BoundaryRank.lean", "boundaryranklean.log", 10),
    ("weightcert76.py", "weightcert.log", 0),
    ("weightdual76.py", "weightdual.log", 0),
    ("uniform76.py", "uniform.log", 0),
    ("sparsecheck76.py", "sparsecheck.log", 0),
    ("twoends76.py", "twoends.log", 0),
    ("shiftcheck76.py", "shiftcheck.log", 0),
    ("FiniteSteps.lean", "finitestepslean.log", 8),
    ("AdjacentOnly.lean", "adjacentonlylean.log", 10),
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
print("Volume 76: 10 scripts and 73 local Lean theorems matched.")
