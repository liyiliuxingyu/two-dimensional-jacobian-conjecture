"""Audit the fixed Git input. No extraction to tracked paths; no execution from archives."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
from io import BytesIO
from zipfile import ZipFile
import subprocess
import sys

REV = "1252503a64060ab2aadf80fd963fdc4e7150a2e7"


def git(*args):
    return subprocess.check_output(["git", *args])


def inspect(key, data):
    with ZipFile(BytesIO(data)) as z:
        if z.testzip() is not None:
            raise ValueError(key)
        files = [p for p in z.infolist() if not p.is_dir()]
        print("ZIP", key, len(files), sha256(data).hexdigest(), sep="\t")
        for p in files:
            if p.filename.lower().endswith(".zip"):
                inspect(key + "!" + p.filename, z.read(p))


def main():
    names = git("ls-tree", "-r", "-z", "--name-only", REV).decode().strip("\0").split("\0")
    print(REV, len(names), sorted(Counter(Path(n).suffix for n in names).items()))
    for name in names:
        if name.endswith(".zip"):
            inspect(name, git("show", REV + ":" + name))
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=True)
        for name in names:
            if not name.endswith(".pdf"):
                continue
            data = git("show", REV + ":" + name)
            result = subprocess.run(["pdftotext", "-enc", "UTF-8", "-", "-"], input=data,
                                    stdout=subprocess.PIPE, check=True)
            (folder / (Path(name).name+".txt")).write_bytes(result.stdout)
            print("PDF", name, result.stdout.count(b"\f"), len(result.stdout), sep="\t")


if __name__ == "__main__":
    main()
