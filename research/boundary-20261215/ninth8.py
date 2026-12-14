"""G108-109: direct checks of two-piece assignments and the root identities."""
from itertools import combinations
import sympy as s
from next8 import EXPECTED

if not __debug__:
    raise RuntimeError("Enable assertions")


def splits(seq):
    for n in range(1,len(seq)):
        for sel in combinations(range(len(seq)),n):
            yield (tuple(seq[i] for i in sel),
                   tuple(x for i,x in enumerate(seq) if i not in sel))


def cases(i):
    p,q,h,m,g,a,b = EXPECTED[i-1]
    assert h==len(a)+len(b)-2
    out=set()
    for a1,a2 in splits(a):
        for b1,b2 in splits(b):
            if sum(a1)!=sum(b1):
                continue
            pair=sorted(((a1,b1),(a2,b2)),key=lambda x:(sum(x[0]),len(x[0]),x))
            gg=tuple((p-1)*(len(x)-2)+p*len(y)-sum(x) for x,y in pair)
            assert all(v>=0 and v%2==0 for v in gg)
            assert sum(gg)+2*(p-1)==6
            out.add((tuple(pair),tuple(v//2 for v in gg)))
    print("two pieces, row",i,sorted(out))
    return len(out)


assert [cases(i) for i in range(1,6)]==[2,1,0,0,1]
z,w,a,c,r,u,d1,d2,d3,L,R0,R1,R2 = s.symbols(
    "z w a c r u d1 d2 d3 L R0 R1 R2")
A,C,R=(s.Function(f)(z) for f in ("A","C","R"))
y=w**2-R
x=z*y+A*w+C
jac=s.Matrix([x,y]).jacobian([z,w]).det()
J=w**3+A.diff(z)*w**2+(C.diff(z)-R)*w+A*R.diff(z)/2
assert s.expand(jac-2*J)==0
lim=u**3+4*a*u**2+(-7*a*r-r**2)*u+3*a*r**2
assert s.expand(lim.subs(u,r))==0
assert s.expand(lim.diff(u).subs(u,r)-r*(2*r+a))==0
# Pair and product coefficients, with R0=1/L.
S,P=s.symbols("S P")
sol=s.solve([S/L+P-a/c,P/L+1/c],[S,P],dict=True)[0]
assert s.cancel(sol[S]-(a*L+L**2)/c)==0 and sol[P]==-L/c
def val(v):
    return d1*v+d2*v**2+d3*v**3
f=d1+d2*S+d3*(S**2-P)
assert s.cancel((val(R1)-val(R2))/(R1-R2)-
                f.subs({S:R1+R2,P:R1*R2}))==0
F=s.Poly(s.cancel(c**2*f.subs(sol)),L)
assert s.expand(F.nth(1)-c*(a*d2+d3))==0
assert (F.nth(3),F.nth(4))==(2*a*d3,d3)
print("G109 Jacobian and root difference coefficients:",F.all_coeffs())
