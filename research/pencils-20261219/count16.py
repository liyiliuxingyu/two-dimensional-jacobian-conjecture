"""G215, conditional on G208 and the four geometric exclusions."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "forks-20261215"))
with redirect_stdout(StringIO()):
    from count15 import retained, result, rows

expected = {
    (9,(8,)): ((3,2,7,8),(1,1,2,2,2),(1,1,3,3)),
    (13,(9,)): ((3,2,8,9),(1,1,1,1,1,2,2),(3,3,3)),
    (29,(5,)): ((4,3,4,6),(3,3),(1,1,2,2)),
    (34,(6,)): ((4,3,5,8),(1,1,3,3),(2,2,4))
}
remove = {(9,(8,)): 'G213', (13,(9,)): "G212", (29,(5,)): "G211", (34,(6,)): "G214"}
inputs = {}
for k,f,z in result:
    if (k,f) not in retained:
        continue
    ((a,b,c),)=z
    inputs[k,f] = (rows[k-1][:4],a,b)
    print(k,f,inputs[k,f],remove.get((k,f),"retained"))
assert inputs==expected
assert inputs.keys()==remove.keys()
print("G215: 4 - 4 = 0 groups")
