"""Check four exact scripts and eight Lean transcripts for volume 62."""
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
    ("NormalReach.lean", "normallean.log", 4),
    ("CyclicRoots.lean", "cycliclean.log", 5),
    ("radial62.py", "radial.log", 0),
    ("TriangleBound.lean", "trianglelean.log", 5),
    ("sphere62.py", "sphere.log", 0),
    ("DirectionOne.lean", "directionlean.log", 4),
    ("twofixed62.py", "twofixed.log", 0),
    ("DiskGenus.lean", "disklean.log", 5),
    ("AffineBudget.lean", "affinelean.log", 7),
    ("RiccatiCross.lean", "riccatilean.log", 4),
    ("projective62.py", "projective.log", 0),
    ("RegularKernel.lean", "regularlean.log", 3),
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
print("Volume 62: four scripts and 37 local Lean theorems matched.")
