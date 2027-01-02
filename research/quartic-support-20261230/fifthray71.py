"""Exact obstruction by nonzero minors in Z[z]/(z^2-z-1)."""
from itertools import product, combinations
from collections import Counter
import sympy as s

t,z=s.symbols("t z")
q=z**2-z-1
target=t**2+t**7
assert s.rem((t+1)*(t**2-z*t+1)*(t**2-(1-z)*t+1)-(t**5+1),q,z)==0


def pair(expr):
    v=s.Poly(s.rem(expr,q,z),z,domain=s.ZZ)
    return int(v.nth(0)),int(v.nth(1))


def test(d,j,h,u,v):
    A=t**j*(t+1)**h*(t**2-z*t+1)**u*(t**2-(1-z)*t+1)**v
    A=s.rem(s.expand(A),q,z)
    e=11-d
    cols=[]
    for i in range(1,(e-1)//2+1):
        B=t**i-t**(e-i)
        J=d*A*B.diff(t)-e*A.diff(t)*B
        cols.append(s.Poly(J,t))
    cols.append(s.Poly(target,t))
    M=s.Matrix([[f.nth(k) for f in cols] for k in range(1,5)])
    for r in combinations(range(M.rows),M.cols):
        a,b=pair(M.extract(r,range(M.cols)).det())
        if a or b:
            assert a*a+a*b-b*b != 0
            return ''.join(str(1+i) for i in r),a,b
    assert (d,j,h,u,v)==(4,2,0,0,0)
    assert A==t**2 and s.expand(cols[0].as_expr()+10*target)==0
    return None


counts=Counter()
for d,j,h,u,v in product(range(4,8),[1,2],range(3),range(3),range(3)):
    if 2*j+h+2*(u+v)!=d:
        continue
    proof=test(d,j,h,u,v)
    counts[d]+=1
    print(d,j,h,u,v,proof)
print("Counts by degree",dict(counts))
print("Only compatible top form S^2 T^2 cannot cancel a linear pole")
