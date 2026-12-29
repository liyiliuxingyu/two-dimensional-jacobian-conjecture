"""B6-16--19. Run with python -B from the repository root.
Exact integer disk enclosures and rational arithmetic, with assertions enabled.
Repeated sixth-volume Horner and rectangle routines use the same scale.
"""
from pathlib import Path
import sys
from fractions import Fraction as Fr
if not __debug__:raise RuntimeError("Do not disable assertions")
root = Path.cwd()
sys.path.insert(0,str(root / "research"/"recurrence-20261214"))
from checkbend7 import (C, S, jets, point, disk, small, ZERO, ONE, conjugate,
                        route, subdivide, val, I, deriv, embedding, new_pair, even_curve)
from seven5 import real_representative
from triple5 import odd_polys,UNITS
from checkbend_extra7 import velocity
O=jets.enclosure()
F=even_curve(*embedding(jets.companions.even))
G=even_curve(*new_pair(jets.companions.even))
E=jets.normalized(real_representative())
R=odd_polys(jets.companions)
B=even_curve(disk(0),disk(1),disk(0))
D=even_curve(disk(0),disk(-1),disk(0))
curves={"B":B,"D":D}
for k,p in [("O",O),("F",F),("G",G),("E",E),("R",R)]:
    for j in range(4 if k in "OR" else 2):
        line=route(p,(-I)**j)
        curves[k+str(j)]=line
        if k in "OFG":curves[k.lower()+str((-j)%(4 if k=="O" else 2))]=conjugate(line)
# Second-order Horner enclosure from four6.py.
def valr(p,t):
    """Second-order Horner enclosure on a real interval."""
    if t.y: return val(p,t)
    a,b=abs(t.x),t.e
    X=Y=E=U=V=F=G=0
    for q in reversed(p):
        G=((a+b)*G+(abs(U)+abs(V)+F)*b*b//S+1)//S+1
        U,V,F=U*t.x//S+X, V*t.x//S+Y, F*a//S+E+3
        X,Y,E=X*t.x//S+q.x, Y*t.x//S+q.y, E*a//S+q.e+3
    return C(X,Y,E+G+(abs(U)+abs(V)+F)*b//S+1)
def sm(p,t):
    c=[valr(row,t) for row in p]
    assert c[0].hi+sum(a.hi//16**j+1 for j,a in enumerate(c) if j>=2)<c[1].lo//16
    z=C(0,0,S//16)
    for _ in range(6):
        d=val(c[1:],z)
        z=-c[0]/d
    return z,d
# Direct meridians. Two near-parallel directions need rectangle bounds.
from pair4 import isolate
def straight(p,q,a,label,b=ZERO):
    U=route(p,q)
    V=route(a,q)
    Q=[]
    for v in U[0][:-1]:Q.append(v+(Q[-1] if Q else disk(0)))
    def test(t):
        x,d=sm(U,t)
        y,_=sm(V,t)
        f=-valr(Q,t)/d
        v=y*f.conj()
        assert f.pos() and ((y-x).pos() or abs(v.y)>v.e or (-y).pos()), (t,x,y,v)
    print(label,subdivide(test,b,ONE),flush=True)
r=isolate(O[0], point('-.6340338457488266', '-.6339999781083627'),12)
f=isolate(F[0], point('.7961278725745032','-.2975407637537607'),12)
from pair4 import ceil
def plus(x,y):return x[0]+y[0], x[1]+y[1]
def neg(x):return -x[1],-x[0]
def prod(x,y):
    q=[a*b for a in x for b in y]
    return min(q)//S,ceil(max(q),S)
def div(x,y):
    assert y[0]>0
    return x[0]*S//y[0 if x[0]<0 else 1], ceil(x[1]*S,y[0 if x[1]>0 else 1])
def rcoeff(p,t):
    a,b=(0,0),(0,0)
    u=(t.x-t.e,t.x+t.e)
    for v in reversed(p):
        a=plus(prod(a,u),(v.x-v.e,v.x+v.e))
        b=plus(prod(b,u),(v.y-v.e,v.y+v.e))
    return a,b
def ratio(a,b):
    p,q=a
    x,y=b
    v=plus(prod(x,x),prod(y,y))
    return div(neg(plus(prod(p,x),prod(q,y))),v),div(plus(prod(p,y),neg(prod(q,x))),v)
def angular(p,t,Q=None):
    a=[rcoeff(row,t) for row in p]
    x=y=(-S//16,S//16)
    for _ in range(5):
        r,s=a[-1]
        for u,v in a[-2:0:-1]:
            r,s=plus(u,plus(prod(x,r),neg(prod(y,s)))), plus(v,plus(prod(x,s),prod(y,r)))
        x,y=ratio(a[0],(r,s))
    return ratio(rcoeff(Q,t),(r,s)) if Q is not None else (x,y)
def rect(v,k):
    p,q=route(O,r),route(v,r)
    Q=[]
    for x in p[0][:-1]:Q.append(x+(Q[-1] if Q else disk(0)))
    def test(t):
        sm(p,t);sm(q,t)
        x,y=angular(p,t,Q)
        u,v=angular(q,t)
        assert x[0]>0 and prod(x,v)[0]>prod(u,y)[1]
    print("O0 avoiding",k,subdivide(test,ZERO,ONE),flush=True)
for k in ['o1','o3']:
    rect(curves[k],k)
for k in ("O0","O2","o1","E0","E1","f1"):
    straight(F,f,curves[k],"F0 avoiding "+k)
for k in ("F0","f1"):
    straight(O,r,curves[k],"O0 avoiding "+k)
for k in ("O0","O1","O2","O3","F0","F1"):
    def eb(t):
        y=sm(E,t)[0]
        x=sm(curves[k],t)[0]
        assert abs(x.y)>x.e or (x-y).pos()
    print("E0 avoiding",k,subdivide(eb,ZERO,Fr(9,10)),flush=True)
def early(t):
    for j in UNITS:
        for X in (O,conjugate(O)):
            u=small(X,r*j*t)
            assert u.x-u.e>65*S//10000
        for X in (F,conjugate(F),E):
            assert small(X,r*j*t).hi*10000<65*S
print("Inner early",subdivide(early,ZERO,Fr(3,50)),flush=True)
for k in ("E0","E1"):
    straight(O,r,curves[k],"O0 late avoiding "+k,Fr(3,50))
def centers():
    h={k:small(curves[k],disk(0)) for k in ("O0","o0","E0","F0","f1")}
    assert all(v.pos() for v in h.values())
    for a,b in [("F0","O0"),("O0","E0"),("E0","o0"),("o0","f1")]:
        z=h[b]*h[a].conj()
        assert z.y>z.e
    assert all(10000*h[k].hi<65*S for k in ("E0","F0","f1"))
    assert 10000*h["O0"].lo>65*S and 1000*h["O0"].hi<8*S
    print("Distinct center directions and bounds verified.")
centers()
# Grouped meridians. The q-disks are proposals, checked by contraction.
def pick(x,y):
    if x=="D":
        return {"B":(".6637749110900301","-.6637749110900301"),
                "G1":(".6636915881398264","-.6636153526275607"),
                "g0":(".6636153526275598","-.6636915881398261")}[y]
    if x=="O0":
        return {"B":("-.6340338457488266","-.6339999781083627"),
                "G0":("-.6336608668544974","-.6338096177129029"),
                "g1":("-.6338438742475986","-.6336268058588078")}[y]
    if x=="E1":return {"B":("0",".8922378176153974"),
                        "G0":("-.016805982509015948",".8780844693413304")}[y]
    if x=="F1":return {"B":(".2975407637537607",".7961278725745032"),
                        "G0":(".2852205371098191",".7944578652809267"),
                        "G1":(".28468486399019116",".7774032981452069"),
                        "g0":(".3000629371606767",".774423671750541")}[y]
    if x=="F0":return {"B":(".7961278725745032","-.2975407637537607"),
                        "G0":(".7774032981452068","-.2846848639901911"),
                        "g1":(".7744236717505412","-.3000629371606767")}[y]
    if x=="f0":return {"B":(".7961278725745032",".2975407637537607"),
                        "G1":(".7744236717505412",".3000629371606767"),
                        "g0":(".7774032981452068",".2846848639901911")}[y]
    if x=="f1":return {"B":("-.2975407637537607",".7961278725745032"),
                        "G0":("-.3000629371606767",".774423671750541"),
                        "g1":("-.28468486399019116",".7774032981452069")}[y]
    raise AssertionError
def smallpair():
    # F has only even terms in q, S F uses -q^2.
    a=point(".796","-.297")
    z=C(a.x,a.y,S//25)
    T=C(0,0,S//400)
    W=[q[::2] for q in F]
    d=z*z
    s=d*T
    x=small(W,s)
    y=small(W,-s)
    u= -d*(velocity(W,s,x)+velocity(W,-s,y))
    assert (u*(x-C(0,0,ceil(S,3000))).conj()).pos()
    assert x.lo>6*S//1000 and y.lo>6*S//1000
    return z
cap=smallpair()
def cross(X,Y,inner,outer):
    a=point(*pick(X,Y))
    d=C(a.x,a.y,S//10**10)
    assert d.hi*100<95*S and d.lo>0
    x,y=curves[X],curves[Y]
    u,v=small(x,a),small(y,a)
    c=velocity(x,a,u)-velocity(y,a,v)
    b=velocity(x,d,small(x,d))-velocity(y,d,small(y,d))
    assert (1-b/c).hi*2<S and ((u-v)/c).hi*2*10**10<S
    pair="F0" in outer and "F1" in outer and X in ("F0","F1")
    if pair:
        z=d if X=="F0" else d*(-I)
        assert (z-C(cap.x,cap.y)).hi<cap.e
    M={k:route(curves[k],d) for k in inner+outer}
    def test(t,part):
        h={k:sm(M[k],t)[0] for k in (X,Y)}
        x,y=h[X],h[Y]
        if part==2:
            z=velocity(M[X],t,x)-velocity(M[Y],t,y)
            assert (z*(c*d).conj()).pos()
        else:assert (x-y).lo>0
        if part==0 and pair:
            assert y.hi<S//3000
        for k in M:
            if k in (X,Y):continue
            if part==0 and pair and k in ("F0","F1"):continue
            rad=max(x.hi,y.hi)
            c0=[valr(a,t) for a in M[k]]
            if c0[0].lo>sum(v.hi*Fr(rad,S)**j for j,v in enumerate(c0) if j):
                continue
            hk=sm(M[k],t)[0]
            r=(hk-y)*(x-y).conj()
            assert abs(r.y)>r.e or ((hk-x)*(hk-y).conj()).pos(),(X,Y,k,t,x,y,hk)
    cuts=[ZERO,Fr(1,20),Fr(99,100),ONE]
    ns=[subdivide(lambda t:test(t,i),cuts[i],cuts[i+1]) for i in range(3)]
    print("Crossing",X,Y,*ns,flush=True)
def group(inner,outer):
    from itertools import combinations
    h={k:small(curves[k],disk(0)) for k in inner+outer}
    for k in inner:assert h[k].hi*10000<3*S
    for k in outer:
        x=h[k]
        assert x.lo>6*S//1000
        for i,j in combinations(inner,2):
            r=(h[i]-x)*(h[j]-x).conj()
            assert abs(r.y)>r.e
        for j in outer:
            if j[0]==k[0]:continue
            r=h[j]*x.conj()
            assert (abs(r.y)-r.e)*10000>3*x.hi
    for X in outer:
        for Y in inner:cross(X,Y,inner,outer)
for inner,outer in [
    (["B","G0"],["F0","F1","E1","f1"]),
    (["B","G1","g0"],["F1","f0","D"]),
    (["B","G0","g1"],["F0","f1","O0"])]:
    group(inner,outer)
def counts():
    from itertools import combinations_with_replacement
    from math import comb
    from collections import Counter
    missing=Counter()
    total=Counter()
    for k in range(6):
        for phase in combinations_with_replacement((1,2,3,4),k):
            if sum(phase)>5:
                continue
            multi=sum(j>1 for j in phase)
            m=31
            weight=1
            for j,n in Counter(phase).items():
                weight*=comb(m,n)*comb(4,j)**n
                m-=n
            for z in range(6):
                for double in range(z+1):
                    w=weight*comb(7,z)*comb(z,double)*2**(z-double)
                    for d in (0,1):
                        i=sum(phase)+z+double+d
                        if i>5:
                            continue
                        total[i]+=w
                        prev=((k<=1 and z<=3)
                              or (k in (2,3) and multi<=1 and z==0)
                              or (k==2 and multi==0 and z==1 and double==0))
                        six=((k in (4,5) and multi<=1 and z==0)
                             or (k in (2,3,4) and multi==0 and z==double==1)
                             or (k in (3,4) and multi==0 and z==1 and double==0)
                             or (k in (2,3) and multi<=1 and z in (1,2) and double==0)
                             or (k==multi==2 and z==0))
                        seven=(k==0 and d==0 and z in (4,5) and double==0)
                        if not (prev or six or seven):
                            assert i==5
                            missing[phase,z,double,d]+=w
    assert all(total[i]==comb(139,i) for i in range(6))
    assert missing=={
        ((),4,0,1):560, ((),4,1,0):1120, ((1,),4,0,0):69440,
        ((1,1),2,1,0):624960, ((1,1),3,0,0):2083200,
        ((1,2),1,1,0):156240, ((2,2),1,0,0):234360,
        ((1,2,2),0,0,0):1941840}
    assert sum(missing.values())==5111720 and total[5]==402073902
    # Missing profiles with two multiple K31 roots: adjacent/adjacent, opposite/any.
    assert comb(31,2)*(4**2+2*4*2+2**2)*14==missing[(2,2),1,0,0]
    for h,w in missing.items():
        print("Profile",h,w)
    print("Old",total[5]-sum(missing.values()),"added",sum(missing.values()),"total",total[5])
counts()
