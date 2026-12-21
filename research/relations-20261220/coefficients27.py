"""Exact quadratic coefficient checks in the full quotient Q[c]/(c_{b+1})."""
import math
from collections import Counter
import sympy as sp

c=sp.Symbol("c")
Poly=lambda f:sp.Poly(f,c,domain=sp.QQ)
zero=Poly(0)
one=Poly(1)

def powers(p,q,b):
    a=sp.Rational(p,q)
    d=[one,Poly(a)]
    for i in range(2,b+2):
        r=(a-i+1)*d[-1]+(2*a-i+2)*Poly(c)*d[-2]
        d.append(r.mul_ground(sp.Rational(1,i)))
    for i,z in enumerate(d):
        other=Poly(sum(sp.binomial(a,i-j)*sp.binomial(i-j,j)*c**j
                       for j in range(i//2+1)))
        assert z==other
    return d

def verify(p,q,m,e,delta,b):
    d=powers(p,q,b)
    mod=d.pop()
    assert mod.degree()>0 and mod.eval(0)!=0 and mod.eval(sp.Rational(1,4))!=0
    assert d[-1].gcd(mod)==one
    P=[one,one,Poly(c)]
    # Coefficients of q P Q' - p P' Q.
    W=[zero]*(b+2)
    for i,x in enumerate(P):
        for j,y in enumerate(d):
            if i+j:
                W[i+j-1]+=x*y*(q*j-p*i)
    assert all(f.rem(mod)==zero for f in W[:-1])
    assert W[-1].gcd(mod)==one
    assert (b+2)*delta==(p+q)*m-1
    assert 2*delta==q*m-e and b*delta==p*m-(1-e)
    # The second root of P(w)=1 is -1/c. Its Q-value need not be
    # assumed distinct in the proof. Record any coincidence in this range.
    coincidence=sum((x*Poly(c)**(b-i)*(-1)**i for i,x in enumerate(d) if i),zero)
    if mod.gcd(coincidence).degree():
        print("common value",p,q,m,e,delta,b,mod.gcd(coincidence).as_expr())
    return mod.degree(),mod.gcd(mod.diff()).degree(),mod.gcd(coincidence).degree()

counts=Counter()
first={}
for q in range(3,18):
    for p in range(q+1,57):
        if math.gcd(p,q)>1:
            continue
        for m in range(1,10):
            for e in (0,1):
                delta,d=divmod(q*m-e,2)
                if d or delta<=m or (p+q)*m-1>22*delta:
                    continue
                b,r=divmod(p*m-(1-e),delta)
                if r:
                    continue
                deg,mult,coll=verify(p,q,m,e,delta,b)
                tag=("Phi" if e else "Psi",m if not e else 0)
                first.setdefault(tag,(p,q,m,delta,b,deg))
                counts["models"]+=1
                counts["root_degree_with_multiplicity"]+=deg
                counts["repeated_degree"]+=mult
                counts["coincidence_degree"]+=coll
                counts["wronskian_entries"]+=b+2
assert len(first)==3
print("first (p,q,m,delta,b,degree)",sorted(first.items()))
print(sorted(counts.items()))
print("Identities modulo the entire coefficient polynomial, including all conjugates.")
print("No local example is a global polynomial map.")
