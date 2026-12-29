"""Q216. New G=6 input, with fresh coarse row numbers (not G139b)."""
import sys
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"seven-20261215"))
import fifth10 as prev

rows=sorted(prev.prev.coarse(6))
records=prev.main(6)
counts=Counter()
for j,block in records.items():
    p,q,h,m,H,A,B=rows[j-1]
    print("row",j,"p q h m H A B",p,q,h,m,H,A,B)
    for pieces,s,g0,K in block:
        N=sum(x[1] for a,b,x in pieces)
        k=len(pieces)
        assert N%s==0 and K==s*g0+N-k-s+1
        passes=2*g0+N//s>=2*k-2
        assert passes==(2*K+2-N>=(2*s-2)*(k-2))
        counts[(k,K,passes)]+=1
        print("  ",pieces,"s g0 K",s,g0,K,"G203h",passes)
assert len(rows)==511 and len(records)==91 and sum(counts.values())==183
print("k K passes count",sorted(counts.items()))
print("surviving",sum(n for (_,_,ok),n in counts.items() if ok))
