"""Check historical transcripts in segments. Use from the repository root.

With no options, run the recursive check through 18, then the native
programs 19..57 separately. Verify the stored nested transcript at every
transition. This is not a single invocation of replay57.py --previous.
For --start 35 (for example), the preceding transcript is read from
volume 35, not freshly replayed. Only the stated range is checked.
"""
import argparse
from hashlib import sha256
import os
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
parser = argparse.ArgumentParser()
parser.add_argument("--start", type=int, default=18, choices=range(18, 58))
parser.add_argument("--stop", type=int, default=57, choices=range(18, 58))
args = parser.parse_args()
assert args.start <= args.stop
top = Path(__file__).resolve().parents[2]
os.environ.update(PYTHONUTF8="1", SYMPY_GROUND_TYPES="python")


def replay(n):
    (path,) = (top / "research").glob("*/replay" + str(n) + ".py")
    return path


def native(n, *flags):
    cmd = [sys.executable, "-B", replay(n), *flags]
    out = subprocess.check_output(cmd, cwd=top, encoding="utf8")
    assert out.endswith("Exact transcript checks passed.\n")
    return out


def digest(text):
    return sha256(text.encode("utf8")).hexdigest()


def logname(n):
    return "history.log" if n == 53 else "previous.log"


def stored(n):
    return (replay(n).parent / logname(n)).read_text(encoding="utf8")


def transition(n, prev):
    path = replay(n)
    log = logname(n)
    code = path.read_text(encoding="utf8")
    call = f'check(here, "{log}", python + [prev / "replay{n-1}.py","--previous"])'
    assert code.split("if args.previous:\n")[-1].strip().splitlines()[0] == call
    assert stored(n) == prev, n
    current = native(n)
    text = f"{path.parent.name} {log} {digest(prev)}\n" + current
    if n < 57:
        assert text == stored(n + 1), n
    return text


if args.start == 18:
    result = native(18, "--previous")
    assert result == stored(19)
    print("native 10--18", digest(result), flush=True)
else:
    result = stored(args.start)
    print("stored input through", args.start - 1, digest(result), flush=True)
for vol in range(max(19, args.start), args.stop + 1):
    print("starting", vol, flush=True)
    result = transition(vol, result)
    print("native", vol, "+ checked link", digest(result), flush=True)
print("End of segment", args.stop)
print(result, end="")
