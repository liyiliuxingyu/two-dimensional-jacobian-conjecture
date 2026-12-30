"""Check 10 exact scripts and 7 Lean transcripts for volume 68."""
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
    ("cubic68.py", "cubic.log", 0),
    ("LowBracket.lean", "lowbracketlean.log", 8),
    ("DirectionCost.lean", "directioncostlean.log", 10),
    ("extent68.py", "extent.log", 0),
    ("RootOrders.lean", "rootorderslean.log", 8),
    ("quadratic68.py", "quadratic.log", 0),
    ("six68.py", "six.log", 0),
    ("ExceptionalTwo.lean", "exceptionaltwolean.log", 5),
    ("bareiss68.py", "bareiss.log", 0),
    ("moment68.py", "moment.log", 0),
    ("LayerRecurrence.lean", "layerrecurrencelean.log", 9),
    ("many68.py", "many.log", 0),
    ("residual68.py", "residual.log", 0),
    ("LayerWeights.lean", "layerweightslean.log", 8),
    ("seventh68.py", "seventh.log", 0),
    ("homogeneous68.py", "homogeneous.log", 0),
    ("ShortInterval.lean", "shortintervallean.log", 8),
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
print("Volume 68: 10 scripts and 56 local Lean theorems matched.")
