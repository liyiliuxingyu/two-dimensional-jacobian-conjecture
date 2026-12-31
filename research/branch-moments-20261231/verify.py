"""Check 7 exact scripts and 7 Lean transcripts for volume 83."""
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
    ("shapes83.py", "shapes.log", 0),
    ("SlopeDefect.lean", "slopedefectlean.log", 9),
    ("TraceCompose.lean", "tracecomposelean.log", 14),
    ("frobenius83.py", "frobenius.log", 0),
    ("jets83.py", "jets.log", 0),
    ("integrals83.py", "integrals.log", 0),
    ("TwoGaps.lean", "twogapslean.log", 12),
    ("twogap83.py", "twogap.log", 0),
    ("SquareTail.lean", "squaretaillean.log", 13),
    ("BoundedWeights.lean", "boundedweightslean.log", 12),
    ("tiny83.py", "tiny.log", 0),
    ("direction83.py", "direction.log", 0),
    ("OrdinaryIndex.lean", "ordinaryindexlean.log", 13),
    ("ResidualCount.lean", "residualcountlean.log", 8),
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
print("Volume 83: 7 scripts and 81 local Lean theorems matched.")
