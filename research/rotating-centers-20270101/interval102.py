"""G6828--6844. Exact bounded checks, independent of the Lean arithmetic proofs."""
from fractions import Fraction as F
from math import gcd
from sympy import Symbol, expand, diff

residues=slopes=low=weights=before=0
first=[]
for e in range(2,171):
    for d in range(2,e):
        b=e+d
        if gcd(e,d)>1:
            continue
        residues+=1
        cand=[j for j in range(1,b) if j%e==d]
        assert cand==[d]
        deg=[i for i in range(e+1,b) if (i-1)%e==0]
        assert deg==[e+1]
        g=d-1
        if b%g:
            continue
        slopes+=1
        t=b//g
        assert t>=3 and g*(t-1)==e+1 and gcd(e,t)==1
        assert gcd(b,e+1)==g and gcd(b-1,g)==1
        assert F((b-1)*t,b).denominator==g and d%t
        for a in range(t,b,t):
            for mu in (d,1):
                j=F((e-a)*mu,d*a)
                assert j.denominator!=1 or j<1
            assert F(b*(a-e),d*a)<1
            low+=1
        for k in range(1,(e-1)//d+1):
            assert g*k<e
            lam=F(e-F(g*k,e),d)
            assert lam>1 and e*lam>d
            weights+=1
        for p in range(e,401,e):
            for q in range(pow(d,-1,e),401,e):
                if q<2 or gcd(p,q)>1:
                    continue
                th=F(e,d*(p+q)-1)
                if (p*th).denominator>1:
                    continue
                k=int(p*th)
                assert 0<k*d<e
                assert e-g*(p+q)*th==(e-g*th)/d
                assert g*k<e and t==th+d*(t-1-(p+q)*th)
                before+=1
                if d>2 and len(first)<4:
                    first.append((e,d,p,q,k))
print("Coprime residues, integer slopes, possible low heights, weight checks",
      residues,slopes,low,weights)
print("Arithmetic survivors before G6827",before,"examples with d>2",first)

odd=cases=0
for e in range(2,151):
    b=2*e+1
    assert F(b,b-e-1).denominator==e
    if e%2==0:
        continue
    odd+=1
    b+=1
    rows=[]
    for D in range(2,b+1,e):
        for J in range(2,D,e):
            for count in range(1,(D-J)//e+1):
                pattern=([1,1] if count==2 else [(D-J)//e])
                for l in range(1+e*count,D,e):
                    if any(l*v==D for v in [J]+pattern):
                        continue
                    if pattern[0]==1:
                        t=F(D,D-l)
                        if t.denominator>1 or t<=2:
                            continue
                        assert D*(t-1)==l*t
                    else:
                        for a in range(1,10):
                            t=1+(2*e+1)*a
                            W=(2*e+2)*a
                            assert t<=W<=2*t and l*W==D*(t-1)
                            cases+=1
                    rows.append((D,J,tuple(pattern),l))
    assert set(rows)=={(e+2,2,(1,),e+1),
        (b,2,(1,1),b-1),(b,e+2,(1,),b-1),(b,2,(2,),b-1)}
    inner=(e+2)*(e+1)
    Ds=e+2
    rad={}
    for l in [e+1,2*e+1]:
        R=1+F((inner-Ds)*l,Ds*l-b)
        if R>e+2:
            rad[l]=R
    assert rad=={e+1:e+3}
    assert b+(rad[e+1]-1)*b*F(e,e+1)==b*(e+2)-2
print("Four-row table, odd e and double-root rows checked",odd,cases)

y=Symbol("y")
c=Symbol("c")
b0=Symbol("b")
for e in range(3,40,2):
    R=y**(2*e)+c*y**e+b0
    L=y**2*R
    G=y*R
    residue=expand((2*e+2)*L*diff(G,y)-(2*e+1)*diff(L,y)*G)
    assert expand(residue+e*(c*y**e+2*b0)*L)==0
print("Two simple orbits: 19 symbolic edge equations")
print("No existence claim for any row.")
