"""Verify this volume offline. Pass --rebuild-braids to include all older checks."""
import argparse
from hashlib import sha256
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parent
ARCHIVES = (
    ("fourth", "JC-plane-fourth-marked-20261212-project.zip", "7dd2dea78c322b8c3888e25ba65f960b27ef4eaf916aed617ca612a101cd14d7"),
    ("fifth", "JC-plane-fifth-contact-20261212-project.zip", "e08fd2cd985744bba0c2da5d28b5c09987c3aeafc3b6d87fd3e5b94b6318354e"),
    ("proof", "JC-plane-contact-20261212-project.zip", "298af0995d263720a6e88f8553d84e4052243f0ff817524019488e56ee900329"),
)


def check(path, expected):
    if sha256(path.read_bytes()).hexdigest() != expected:
        raise SystemExit(f"SHA-256 mismatch: {path.name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prior", action="store_true", help="also run each previous project's standard checks")
    parser.add_argument("--rebuild-braids", action="store_true", help="also run all older checks including reconstruction of 5,115 marked braid segments")
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("Enable assertions by running without -O or PYTHONOPTIMIZE.")
    tests = []
    entries = (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    for line in entries:
        checksum, name = line.split("  ", 1)
        path = ROOT / name
        check(path, checksum)
        if path.parent == ROOT and name.startswith("verify_") and name.endswith(".py") and name != Path(__file__).name:
            tests.append(name)
    print(f"All {len(entries)} current volume checksums matched.", flush=True)
    with TemporaryDirectory() as temp:
        base = Path(temp)
        current = ROOT
        dependencies = []
        for label, name, expected in ARCHIVES:
            archive = current / "prior-source" / name
            check(archive, expected)
            current = base / label
            with ZipFile(archive) as source:
                source.extractall(current)
            dependencies.insert(0, str(current))
        env = os.environ.copy()
        env["PYTHONPATH"] = os.pathsep.join(dependencies)
        print("Dependency checks passed.", flush=True)
        for name in tests:
            print(f"Running {name}", flush=True)
            subprocess.run([sys.executable, "-B", name], cwd=ROOT, env=env, check=True)
        if args.prior or args.rebuild_braids:
            mode = "--rebuild-braids" if args.rebuild_braids else "--prior"
            env.pop("PYTHONPATH", None)
            subprocess.run([sys.executable, "-B", "verify_project.py", mode], cwd=base / "fourth", env=env, check=True)
    print("Verification complete.", flush=True)


if __name__ == "__main__":
    main()
