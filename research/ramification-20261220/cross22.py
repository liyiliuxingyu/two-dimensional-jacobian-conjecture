"""Compare the rigorously bounded tests at every start, not just the empty result."""
from polygon22 import polygon, node
from checkpath22 import chain, branch, cap, inputs
from fractions import Fraction as Q

# Nonempty controls. For m=1, J=2 the terminal has s=2, v=1
# and degree 3 with admissible entering width 3. For m=2, J=3
# use s=3, v=1, yielding degree 4 at entering width 2.
assert (1,3) in node(1,2,3) and (1,3) in branch(1,2)
assert (2,4) in node(2,3,2) and (2,4) in branch(2,3)
assert (1,3) not in node(1,2,Q(5,2))
assert len(inputs) == 99
all_strong = all_weak = 0
for b,a,ell in sorted(set(r[:3] for r in inputs)):
    assert a>b>0
    strong = {p for p in polygon(a=a,n=b,first=ell) if p[1]<=cap}
    weak = chain(x=a,y=b,required=ell)
    target = {r[3:] for r in inputs if r[:3]==(b,a,ell)}
    assert strong <= weak, ((b,a,ell),strong-weak)
    assert target and not (target & weak)
    if strong:
        print("(B,A,l)",(b,a,ell),"need",sorted(target),"possible",sorted(strong))
    all_strong += len(strong)
    all_weak += len(weak)
assert all_weak > all_strong > 0
print("bounded pairs across all starts",all_strong,all_weak)
print("All required pairs excluded by both tests.")
