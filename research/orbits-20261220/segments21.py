"""Recheck volumes 10-20, one volume at a time, without recursively
restarting a successful subtree. No failed subprocess is accepted.

Print SHA-256 hashes of the staged checks on stderr and only the
reconstructed output of replay20.py --previous on stdout. The latter
must also match a direct recursive run in a sufficiently large environment.
"""
from pathlib import Path
from hashlib import sha256
import os
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
root = here.parents[1]
os.environ["PYTHONUTF8"] = "1"
os.environ["SYMPY_GROUND_TYPES"] = "python"
py = [sys.executable, "-B"]
done = "Exact transcript checks passed.\n"


def proof_line(folder, name, actual):
    if actual != (folder / name).read_text(encoding="utf8"):
        raise AssertionError((folder, name))
    return f"{folder.name} {name} {sha256(actual.encode()).hexdigest()}\n"


def run(source, *args):
    print("Running", source.parent.name, source.name, *args, file=sys.stderr, flush=True)
    return subprocess.check_output(py + [source, *args], cwd=root, encoding="utf8")


def replay(i):
    [script] = here.parent.glob(f"*/replay{i}.py")
    return script.parent, script


if __name__ == "__main__":
    prev, script = replay(11)
    actual = run(script, "--previous")
    for i in range(12, 21):
        folder, script = replay(i)
        prior = proof_line(folder, "previous.log", actual)
        print(prior, file=sys.stderr, end="", flush=True)
        regular = run(script)
        if not regular.endswith(done):
            raise AssertionError(script)
        extra = ""
        if i == 15:
            extra = proof_line(prev, "pairs.log", run(prev / "pairs14.py"))
        if i == 16:
            extra = proof_line(prev, "direct.log", run(prev / "direct15.py"))
        actual = (prior + regular if i >= 19 else
                  regular.removesuffix(done) + prior + extra + done)
        prev = folder
    sys.stdout.write(actual)
