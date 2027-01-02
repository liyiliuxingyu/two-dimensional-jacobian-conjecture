"""Recheck a suffix one volume at a time, preserving actual stdout per step."""
import argparse
from hashlib import sha256
from pathlib import Path
import os
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
parser = argparse.ArgumentParser()
parser.add_argument("--start", type=int, default=99, choices=range(99,104))
parser.add_argument("--end", type=int, default=103, choices=range(99,104))
args = parser.parse_args()
assert args.start<=args.end
here = Path(__file__).resolve().parent
root = here.parents[1]
folders = ["double-origin-20261231", "vertical-centers-20261231",
           "quadratic-bases-20261231", "rotating-centers-20270101",
           "simple-directions-20270101"]
os.environ.update(PYTHONUTF8="1",PYTHONDONTWRITEBYTECODE="1",
                  SYMPY_GROUND_TYPES="python",PYTHONHASHSEED="0")

def read(path):
    return path.read_text(encoding="utf8")

def digest(s):
    return sha256(s.encode()).hexdigest()

def save(path,s):
    if path.exists():
        assert read(path)==s
    else:
        with path.open("x",encoding="utf8",newline="\n") as out:
            out.write(s)

base = here.parent/folders[0]
past = read(base/"previous.log")
assert past==read(base/"previous.expected")
print("Archived 10-98 transcript",digest(past),flush=True)
for v in range(args.start,args.end+1):
    folder = here.parent/folders[v-99]
    record = here/f"suffix{v}.log"
    if v>99:
        prev = here.parent/folders[v-100]
        combined = "".join(f"{prev.name} {f} {digest(read(prev/f))}\n"
                           for f in ("previous.expected","verify.log"))
        assert combined+"Exact transcript checks passed.\n"==read(folder/"previous.expected")
    actual = subprocess.check_output([sys.executable,"-B",folder/f"replay{v}.py"],
                                     cwd=root,encoding="utf8")
    assert actual==read(folder/"replay.log")
    assert actual.splitlines()[0]==f"{folder.name} verify.log {digest(read(folder/'verify.log'))}"
    save(record,actual)
    print(v,"replay per volume",digest(actual),flush=True)
print("Requested suffix passed. This is not a single native recursive run.")
