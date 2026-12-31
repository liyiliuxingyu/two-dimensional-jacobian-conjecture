"""Check 7 exact scripts and 7 Lean transcripts for volume 93."""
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
    ("CornerWeights.lean", "cornerweightslean.log", 8),
    ("cornercheck93.py", "cornercheck.log", 0),
    ("ShortCubic.lean", "shortcubiclean.log", 8),
    ("FifthResidual.lean", "fifthresiduallean.log", 7),
    ("fifthcheck93.py", "fifthcheck.log", 0),
    ("fifthbands93.py", "fifthbands.log", 0),
    ("TwoTangencies.lean", "twotangencieslean.log", 5),
    ("thirdwall93.py", "thirdwall.log", 0),
    ("MiddleRoot.lean", "middlerootlean.log", 5),
    ("rationalpower93.py", "rationalpower.log", 0),
    ("fifthpower93.py", "fifthpower.log", 0),
    ("NextPower.lean", "nextpowerlean.log", 7),
    ("SheetBounds.lean", "sheetboundslean.log", 9),
    ("sheetcost93.py", "sheetcost.log", 0),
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
print("Volume 93: 7 scripts and 49 local Lean theorems matched.")
