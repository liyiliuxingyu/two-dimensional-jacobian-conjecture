"""Reproduce replay41 --previous one volume at a time, starting at 10/11.
From repository root, use the same Python, Lean and Mathlib as replay42.
Optional inclusive ranges (e.g. 11-20 21-41) let a stopped run be resumed.
"""
from pathlib import Path
import hashlib
import os
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

os.environ["PYTHONUTF8"] = "1"
os.environ["SYMPY_GROUND_TYPES"] = "python"
V = Path("research")
end = "Exact transcript checks passed.\n"


def path(i):
    x, = V.glob(f"*/replay{i}.py")
    return x


def digest(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def extra(folder, name, prog):
    raw = subprocess.check_output([sys.executable, "-B", folder / prog], encoding="utf8")
    assert raw == (folder / name).read_text(encoding="utf8"), name
    return f"{folder.name} {name} {digest(raw)}\n"


def run(i):
    x = path(i)
    args = [sys.executable, "-B", x]
    if i == 11:
        args.append("--previous")
    raw = subprocess.check_output(args, encoding="utf8")
    assert raw.endswith(end), i
    if i >= 12:
        local = x.parent / "replay.log"
        prev = (x.parent / "previous.log").read_text(encoding="utf8")
        link = f"{x.parent.name} previous.log {digest(prev)}\n"
        if i <= 18:
            if i == 15:
                link += extra(path(14).parent, "pairs.log", "pairs14.py")
            if i == 16:
                link += extra(path(15).parent, "direct.log", "direct15.py")
            raw = raw.removesuffix(end) + link + end
            assert raw == local.read_text(encoding="utf8"), i
        else:
            if local.is_file():
                assert raw == local.read_text(encoding="utf8"), i
            raw = link + raw
    if i < 41:
        next_log = (path(i+1).parent / "previous.log").read_text(encoding="utf8")
        if raw != next_log:
            print("got", repr(raw), "expected", repr(next_log), flush=True)
            raise AssertionError(i)
    else:
        assert raw == (Path(__file__).parent / "previous.log").read_text(encoding="utf8"), i
    print(i, x.parent.name, digest(raw), flush=True)


if __name__ == "__main__":
    for x in sys.argv[1:] or ["11-41"]:
        left, right = map(int, x.split("-"))
        assert 11 <= left <= right <= 41
        for i in range(left, right+1):
            run(i)
