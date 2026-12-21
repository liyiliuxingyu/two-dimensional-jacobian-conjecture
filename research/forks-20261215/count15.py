"""G208 is conditional on the geometry of G202, G204, G206 and G207."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "triples-20261215"))
with redirect_stdout(StringIO()):
    from count14 import result, rows

remove = {(1,(1,5)): "G204d-f", (1,(4,2)): "G204g-q",
          (13,(6,2)): "G206", (16,(9,)): "G207"}
retained = []
assert len(result)==8
for k,f,z in result:
    if (k,f) in remove:
        print(remove[k,f], "removed", k,f)
        continue
    retained.append((k,f))
    assert all(c[:2]==(1,1) for _,_,c in z)
    print("retained", k, rows[k-1][:5], f, [(A,B) for A,B,_ in z])
assert retained == [(9,(8,)),(13,(9,)),(29,(5,)),(34,(6,))]
print("G208: remaining",len(retained),"single",sum(len(f)==1 for _,f in retained))
