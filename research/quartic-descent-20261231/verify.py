"""Check 7 exact scripts and 9 Lean transcripts for volume 82."""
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
    ("rankpoly82.py", "rankpoly.log", 0),
    ("resultants82.py", "resultants.log", 0),
    ("LeadingQuartic.lean", "leadingquarticlean.log", 8),
    ("SpecializeResult.lean", "specializelean.log", 4),
    ("DetectedMinor.lean", "detectedminorlean.log", 8),
    ("products82.py", "products.log", 0),
    ("seventh82.py", "seventh.log", 0),
    ("CoupledTop.lean", "coupledtopl.log", 9),
    ("PolynomialPair.lean", "polynomialpairlean.log", 25),
    ("RankWindow.lean", "rankwindowlean.log", 17),
    ("octave82.py", "octave.log", 0),
    ("octsmall82.py", "octsmall.log", 0),
    ("OctaveTop.lean", "octavetoplean.log", 7),
    ("octseven82.py", "octseven.log", 0),
    ("LinearReduction.lean", "linearreductionlean.log", 5),
    ("FourOrders.lean", "fourorderslean.log", 9),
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
print("Volume 82: 7 scripts and 92 local Lean theorems matched.")
