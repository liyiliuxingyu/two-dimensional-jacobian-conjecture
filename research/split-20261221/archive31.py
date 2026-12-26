"""Read-only audit of the corrected links. Run chain31.py for the calculations."""
from hashlib import sha256
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
folders = {}
for i in range(27,32):
    prog, = here.parent.glob(f'*/replay{i}.py')
    folders[i] = prog.parent
def read(file):
    return file.read_text(encoding="utf8")

def digest(value):
    return sha256(value.encode()).hexdigest()

def line(index,table):
    return f"{folders[index].name} previous.log {digest(table[index])}\n"

def audit():
    fingerprints = {
        29:"1ae38464f5595e0892f4a5d700eacea9811556349e34ea066bca31f27947e1ec",
        30:"3d52de8a934730cfeb7225d6053ad9f0acf9ba0cabf2a1fc625addd3903cf234",
        31:"3ea62d556c47312214f69e7e803dd432235a580b4a0f313cbb7d6f672c923105"}
    corrected = {i:read(folders[i]/"previous.log") for i in folders}
    archived = dict(corrected)
    for i in range(29,32):
        archived[i] = read(here/f"archived{i}.log")
        assert digest(archived[i]) == fingerprints[i]
        previous = 27 if i==29 else i-1
        suffix = read(folders[i-1]/"replay.log")
        assert archived[i] == line(previous,archived)+suffix
        assert corrected[i] == line(i-1,corrected)+suffix
        print(i,"original",digest(archived[i]),"corrected",digest(corrected[i]))
    print("Only the links changed. Recompute with chain31.py.")

if __name__=="__main__":
    audit()
