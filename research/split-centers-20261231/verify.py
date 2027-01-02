"""Check 6 exact scripts and 8 Lean transcripts for volume 87."""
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
    ("latecenters87.py", "latecenters.log", 0),
    ("FifthDistances.lean", "fifthdistanceslean.log", 8),
    ("FirstCharacters.lean", "firstcharacterslean.log", 9),
    ("earlycenters87.py", "earlycenters.log", 0),
    ("WideDegrees.lean", "widedegreeslean.log", 7),
    ("OuterRows.lean", "outerrowslean.log", 9),
    ("outercells87.py", "outercells.log", 0),
    ("TailRows.lean", "tailrowslean.log", 9),
    ("QuarterPair.lean", "quarterpairlean.log", 7),
    ("quartergrid87.py", "quartergrid.log", 0),
    ("OrderDigits.lean", "orderdigitslean.log", 5),
    ("orderdigits87.py", "orderdigits.log", 0),
    ("MirrorWindow.lean", "mirrorwindowlean.log", 6),
    ("mirrorcoeff87.py", "mirrorcoeff.log", 0),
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
print("Volume 87: 6 scripts and 60 local Lean theorems matched.")
