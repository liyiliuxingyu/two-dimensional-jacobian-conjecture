"""Check 6 exact scripts and 7 Lean transcripts for volume 79."""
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
    ("LogGap.lean", "loggaplean.log", 15),
    ("rootpairs79.py", "rootpairs.log", 0),
    ("momentcheck79.py", "momentcheck.log", 0),
    ("CentralBounds.lean", "centralboundslean.log", 15),
    ("LeadingRange.lean", "leadingrangelean.log", 5),
    ("second79.py", "second.log", 0),
    ("CriticalDegree.lean", "criticaldegreelean.log", 6),
    ("QuadraticCut.lean", "quadraticcutlean.log", 10),
    ("vertical79.py", "vertical.log", 0),
    ("OddCritical.lean", "oddcriticallean.log", 8),
    ("oddjet79.py", "oddjet.log", 0),
    ("CompanionTerms.lean", "companiontermslean.log", 12),
    ("trace79.py", "trace.log", 0),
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
print("Volume 79: 6 scripts and 71 local Lean theorems matched.")
