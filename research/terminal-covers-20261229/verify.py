"""Check nine exact scripts and nine Lean transcripts for volume 61."""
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
    ("small61.py", "small.log", 0),
    ("TerminalRange.lean", "rangelean.log", 5),
    ("lifts61.py", "lifts.log", 0),
    ("independent61.py", "independent.log", 0),
    ("ShiftGauge.lean", "gaugelean.log", 7),
    ("columns61.py", "columns.log", 0),
    ("FiveColumns.lean", "columnslean.log", 7),
    ("simultaneous61.py", "simultaneous.log", 0),
    ("TerminalShifts.lean", "terminallean.log", 4),
    ("CrossBounds.lean", "crosslean.log", 9),
    ("cross61.py", "cross.log", 0),
    ("SameWeight.lean", "samelean.log", 7),
    ("ProjectiveEnd.lean", "projlean.log", 5),
    ("projective61.py", "projective.log", 0),
    ("ContactBudget.lean", "contactlean.log", 7),
    ("contact61.py", "contact.log", 0),
    ("twocol61.py", "twocol.log", 0),
    ("TwoAnchors.lean", "twolean.log", 7),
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
print("Volume 61: nine scripts and 58 local Lean theorems matched.")
