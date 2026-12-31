"""Extend an archived successful 10--94 transcript by running 95--97 individually."""
from hashlib import sha256
from pathlib import Path
import os
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
os.environ.update(PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1",
                  SYMPY_GROUND_TYPES="python", PYTHONHASHSEED="0")
here = Path(__file__).resolve().parent
root = here.parents[1]
names = ("residual-sheets-20261231", "omitted-exponents-20261231",
         "conjugate-traces-20261231", "companion-contacts-20261231")
folders = [here.parent / name for name in names]


def digest(text):
    return sha256(text.encode("utf8")).hexdigest()


def line(folder, filename):
    data = (folder / filename).read_text(encoding="utf8")
    return f"{folder.name} {filename} {digest(data)}\n"


last = (folders[1] / "previous.log").read_text(encoding="utf8")
assert digest(last) == "5aa934e44d9ba65e95ff2231cb40be00de22a3496062dfdd1b9aed2c9bb23b5b"
assert last == (line(folders[0], "previous.expected") + line(folders[0], "verify.log")
                + "Exact transcript checks passed.\n")
print("archived 10--94", digest(last), flush=True)
for number, folder in enumerate(folders[1:], 95):
    assert last == (folder / "previous.expected").read_text(encoding="utf8")
    actual = subprocess.check_output([sys.executable, "-B", folder / f"replay{number}.py"],
                                     encoding="utf8", cwd=root)
    assert actual == (folder / "replay.log").read_text(encoding="utf8")
    assert actual == line(folder, "verify.log") + "Exact transcript checks passed.\n"
    last = line(folder, "previous.expected") + actual
    print("replayed", number, digest(actual), "linked", digest(last), flush=True)
print("No new recursive execution of the archived prefix was assumed.")
