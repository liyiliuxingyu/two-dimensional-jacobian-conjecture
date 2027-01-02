"""Check 5 exact scripts and 7 Lean transcripts for volume 75."""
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
    ("firsttop75.py", "firsttop.log", 0),
    ("FirstEdge.lean", "firstedgelean.log", 12),
    ("CentralSum.lean", "centralsumlean.log", 10),
    ("TwoPoles.lean", "twopoleslean.log", 13),
    ("dualnorm75.py", "dualnorm.log", 0),
    ("LogCount.lean", "logcountlean.log", 8),
    ("seventh75.py", "seventh.log", 0),
    ("SevenCases.lean", "sevencaseslean.log", 10),
    ("criticalunit75.py", "criticalunit.log", 0),
    ("CriticalUnit.lean", "criticalunitlean.log", 13),
    ("oddequations75.py", "oddequations.log", 0),
    ("LastSign.lean", "lastsignlean.log", 11),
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
print("Volume 75: 5 scripts and 77 local Lean theorems matched.")
