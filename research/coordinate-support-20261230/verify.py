"""Check 7 exact scripts and 7 Lean transcripts for volume 72."""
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
    ("bezout72.py", "bezout.log", 0),
    ("DiagonalSigns.lean", "diagonalsignslean.log", 9),
    ("WeightedResidue.lean", "weightedresiduelean.log", 11),
    ("weighted72.py", "weighted.log", 0),
    ("branches72.py", "branches.log", 0),
    ("DistinctEnds.lean", "distinctendslean.log", 12),
    ("coordinate72.py", "coordinate.log", 0),
    ("OldBase.lean", "oldbaselean.log", 12),
    ("triples72.py", "triples.log", 0),
    ("LaurentWidth.lean", "laurentwidthlean.log", 12),
    ("sixth72.py", "sixth.log", 0),
    ("SingleSix.lean", "singlesixlean.log", 12),
    ("blocks72.py", "blocks.log", 0),
    ("BlockWeights.lean", "blockweightslean.log", 12),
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
print("Volume 72: 7 scripts and 80 local Lean theorems matched.")
