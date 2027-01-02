"""Check 6 exact scripts and 6 Lean transcripts for volume 80."""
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
    ("JointLoss.lean", "jointlosslean.log", 7),
    ("labeltest80.py", "labeltest.log", 0),
    ("ContactIndex.lean", "contactindexlean.log", 11),
    ("contact80.py", "contact.log", 0),
    ("AxialSign.lean", "axialsignlean.log", 7),
    ("axial80.py", "axial.log", 0),
    ("Coincidence.lean", "coincidencelean.log", 13),
    ("wronskian80.py", "wronskian.log", 0),
    ("evenpoints80.py", "evenpoints.log", 0),
    ("EvenFibers.lean", "evenfiberslean.log", 10),
    ("OuterFactor.lean", "outerfactorlean.log", 11),
    ("outercheck80.py", "outercheck.log", 0),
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
print("Volume 80: 6 scripts and 59 local Lean theorems matched.")
