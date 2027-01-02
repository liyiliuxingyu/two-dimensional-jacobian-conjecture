"""Audit predecessor paths and transcript digests, then re-run requested volumes."""
import argparse
import ast
from hashlib import sha256
from pathlib import Path
import os
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
parser = argparse.ArgumentParser()
parser.add_argument("--start", type=int, default=104, choices=range(104,112))
parser.add_argument("--end", type=int, default=111, choices=range(104,112))
parser.add_argument("--check-only", action="store_true")
args = parser.parse_args()
assert args.start<=args.end
here = Path(__file__).resolve().parent
folders = [
    "simple-directions-20270101",
    "conjugate-differences-20270101",
    "paired-branches-20270101",
    "graded-sections-20270101",
    "balanced-disks-20270101",
    "local-quotients-20270102",
    "root-jets-20270102",
    "mixed-primitives-20270102",
    "quadratic-edge-20270102"
]
os.environ.update(PYTHONUTF8="1",PYTHONDONTWRITEBYTECODE="1",
                  SYMPY_GROUND_TYPES="python",PYTHONHASHSEED="0")

def read(path):
    return path.read_text(encoding="utf8")

def digest(s):
    return sha256(s.encode()).hexdigest()

def validate(n):
    prev = here.parent / folders[n-104]
    folder = here.parent / folders[n-103]
    script = folder/f"replay{n}.py"
    tree = ast.parse(read(script))
    assigns = [x for x in tree.body if isinstance(x,ast.Assign)
               and ast.unparse(x.targets[0])=="prev"]
    assert len(assigns)==1
    assert ast.unparse(assigns[0].value)==f"here.parent / {prev.name!r}",n
    calls = [x for x in ast.walk(tree) if isinstance(x,ast.Call)
             and ast.unparse(x.func)=="check" and len(x.args)==4]
    assert len(calls)==1
    assert [ast.unparse(a) for a in calls[0].args]==[
        "here", "'previous.expected'", f"prev / 'replay{n-1}.py'", "'--previous'"]
    assert (prev/f"replay{n-1}.py").is_file()
    combined = "".join(f"{prev.name} {f} {digest(read(prev/f))}\n"
                        for f in ("previous.expected","verify.log"))
    assert combined+"Exact transcript checks passed.\n"==read(folder/"previous.expected")
    print(n,prev.name,digest(read(folder/"previous.expected")),flush=True)

for n in range(104,112):
    validate(n)
if not args.check_only:
    for n in range(args.start,args.end+1):
        folder = here.parent/folders[n-103]
        s = subprocess.check_output([sys.executable,"-B",folder/f"replay{n}.py"],
                                    cwd=here.parents[1],encoding="utf8")
        assert s==read(folder/"replay.log")
        assert s.splitlines()[0]==f"{folder.name} verify.log {digest(read(folder/'verify.log'))}"
        print(n,"default replay",digest(s),flush=True)
    print("Requested volumes passed separately. Historical recursion was not invoked.")
