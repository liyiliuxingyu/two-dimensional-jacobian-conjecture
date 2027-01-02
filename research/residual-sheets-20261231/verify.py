"""Check 4 exact scripts and 6 Lean transcripts for volume 94."""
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
    ("OuterPhase.lean", "outerphaselean.log", 6),
    ("earlymatrix94.py", "earlymatrix.log", 0),
    ("CriticalAdjunction.lean", "criticaladjunctionlean.log", 6),
    ("phasepowers94.py", "phasepowers.log", 0),
    ("DiskReturn.lean", "diskreturnlean.log", 6),
    ("AllGroups.lean", "allgroupslean.log", 7),
    ("wholesums94.py", "wholesums.log", 0),
    ("LastScale.lean", "lastscalelean.log", 7),
    ("onegrowth94.py", "onegrowth.log", 0),
    ("ScaleGap.lean", "scalegaplean.log", 5),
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
print("Volume 94: 4 scripts and 37 local Lean theorems matched.")
