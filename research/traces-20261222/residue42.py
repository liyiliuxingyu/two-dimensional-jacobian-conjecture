"""G1464. Check the quintic and evaluate a six-by-six residue matrix."""
import sympy as S
x=S.Symbol('x')
def residues(h,p):
    H=S.Poly(sum(v*x**j for j,v in enumerate(h)),x,modulus=p)
    D=H.diff()
    X=S.Poly(x,x,modulus=p)
    Y=(H-1).exquo(X)
    def col(a,b,c):
        f=H*(a*pow(2,-1,p))-(a*X+b)*D
        E=(X*f**2).quo(H)*pow(4,-1,p)
        R=X*f**3-2*E*H*f-c*pow(2,-1,p)*H*Y*f
        assert R.degree()<=22
        for i in reversed(range(17)):
            v=int(R.nth(i+6))*pow(int(H.LC())*(i-21),-1,p)%p
            if v:
                N=v*X**i
                R-=N.diff()*H-3*N*D
            assert R.degree()<i+6
        return [int(R.nth(i))%p for i in range(6)]
    A=[col(1,i,0) for i in range(4)]
    for i in range(2):A.append([(u-v)%p for u,v in zip(col(1,i,1),A[i])])
    M=S.Matrix(A).T
    print("nodes",p,h)
    print(M)
    print('det',M.det()%p)
    assert M.det()%p==14
    return M

from pathlib import Path
from ast import literal_eval, parse, Assign
source=Path(__file__).with_name("exact42.py").read_text(encoding="utf8")
data=next(literal_eval(a.value) for a in parse(source).body
          if isinstance(a,Assign) and getattr(a.targets[0],"id","")=="data")
P=S.Poly(sum(c*x**j for j,c in enumerate(data[0])),x,modulus=67)
X=S.Poly(x,x,modulus=67)
u=S.Poly(1,x,modulus=67)
for _ in range(67**2):u=(u*X).rem(P)
print(P,u-X)
assert P.degree()==5 and P.gcd(u-X).degree()==0
p=23
def ev(r):return sum(c*20**j for j,c in enumerate(r))%p
assert ev(data[0])==0
units=[r[-1]%p for r in data]
print('last column',units)
assert all(units)
h=[1,20]+[-ev(r[:5])*pow(r[5],-1,p)%p for r in data[1:]]
assert h==[1,20,18,0,14,0,19,4]
residues(h,p)
