"""Check five exact scripts and seven Lean transcripts for volume 63."""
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
    ("double63.py", "double.log", 0),
    ("PairIndex.lean", "pairlean.log", 5),
    ("OrbitOrders.lean", "orderslean.log", 3),
    ("FiveEnds.lean", "fivelean.log", 6),
    ("orders63.py", "orders.log", 0),
    ("TripleCounts.lean", "triplelean.log", 5),
    ("GroupedEnds.lean", "grouplean.log", 6),
    ("triple63.py", "triple.log", 0),
    ("braid63.py", "braid.log", 0),
    ("TwistAction.lean", "twistlean.log", 5),
    ("LastSplit.lean", "lastlean.log", 5),
    ("parents63.py", "parents.log", 0),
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
print("Volume 63: five scripts and 35 local Lean theorems matched.")
