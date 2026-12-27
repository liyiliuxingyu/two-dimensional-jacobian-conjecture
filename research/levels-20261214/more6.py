"""B6-12. Divided differences for three nontrivial rotations of O.
Run python -B research/levels-20261214/more6.py from the repository root.
"""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(sys.argv[1]) if len(sys.argv)>1 else Path.cwd()
sys.path.insert(0,str(root.resolve() / "research" / "bounds-20261214"))
from triple5 import (C, S, jets, Fr, point, disk, small, UNITS, ZERO, ONE, M,
                     route, isolate, subdivide, val, outside, imaginary, I)
from pair4 import slope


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

A = jets.enclosure()
D = jets.normalized(list(map(disk, [0,0,-1,0,0])))
r = isolate(A[0], point('-.6340338457488266', '-.6339999781083627'),12)


def direction():
    p=route(A,r)
    a=small(A,disk(0))
    d=slope(p,[row[0] for row in p],a,disk(0))
    v=d*a.conj()
    assert v.y>v.e and v.x-v.e>v.y+v.e
    print("Direction of outward first variation has angle in (0,pi/4).")


direction()
def same_phase():
    p=route(A,r)
    Q=[]
    for j in p[0][:-1]:
        Q.append(j+(Q[-1] if Q else disk(0)))
    for k in (1,2,3):
        h=route(A,r*I**k)
        divrows=[[(u-v) for u,v in zip(a[1:],b[1:])] for a,b in zip(p,h)]
        def test(t):
            x,d=sm(p,t)
            y,_=sm(h,t)
            f=-valr(Q,t)/d
            g=val([valr(row,t) for row in divrows],x)
            div=sum(valr(row,t)*sum(x**m*y**(j-1-m) for m in range(j)) for j,row in enumerate(h) if j)
            v=(g/div)*f.conj()
            assert f.pos() and (v.y>v.e if k==1 else v.y < -v.e)
        print("Divided difference for k =",k,subdivide(test,ZERO,ONE),flush=True)
same_phase()

def outer_star():
    u=C(S,-S)
    lines=[route(A,u*x) for x in UNITS]
    ims=[imaginary(p) for p in lines]
    W=route(D,u)
    def outer(t):
        y=small(W,t)
        for p,ip in zip(lines,ims):outside(p,t,y,Fr(1,16),ip)
    def inner(t):
        for p in lines:assert small(p,t).hi *1000<12*S
    print("D*",subdivide(inner,ZERO,M),subdivide(outer,M,Fr(67,100)),flush=True)
outer_star()

def counts():
    from math import comb
    old=[1,139,9591,437989,14874326,396922450,1898497998,2469958546,1189593349,235666991,11935,1085]
    add=[0]*len(old)
    for s in (2,3,4):
        for t in (2,3,4):
            if s==t==4:
                continue
            for d in (0,1):
                add[s+t+d]+=comb(31,2)*comb(4,s)*comb(4,t)
    final=[a+b for a,b in zip(old,add)]
    assert add[4]==16740
    assert comb(139,4)-final[4]==comb(7,4)*16==560
    print("New by degree:",add)
    print("Cumulative by degree:",final)


counts()
