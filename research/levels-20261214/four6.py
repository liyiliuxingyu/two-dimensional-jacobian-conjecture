"""Certified extension of B6-6 and B6-8. Run from the repository root with python -B."""
from pathlib import Path
import sys
if not __debug__: raise RuntimeError("Enable assertions")
root = Path(sys.argv[1]) if len(sys.argv)>1 else Path.cwd()
sys.path.insert(0,str(root.resolve() / "research" / "bounds-20261214"))
from triple5 import (C, S, jets, Fr, point, disk, small, UNITS, ZERO, ONE, M, conjugate, route, isolate, subdivide, val, odd_polys, outside, imaginary, I)
from seven5 import real_representative
def second():
    from pair31 import fs, evp, orb, mp, normalized
    proposals=[('-0.0364882330056125867870182523399848724999341352801889481710617323219497272785832887140305', '0.2529276101083701877237265215188455072189417014837453778642482271981858910761595338280847'), ('0.3404571049295484086212992462690882041334770430269393010973958234848567665255481571384588', '0.3863021981469805061356996446796827380195802228944468386031129668154336029742155850577527'), ('-0.237195559211943439674252319109933574921137209094400412951688152044778578835370398007569', '0.05204659814203069399824150427758495301896834477943242871483671239647403550362060195096207'), ('0.337442730748414555113502951737944347533811561200933406595928036662994142341875654022304', '-0.2705851955523592309521977370936559071212372070571908791427264151114630079359286338529113'), ('0.03549094829641190388846120406939501483784832833161137304069852205609586482487821460141345', '-0.20339694398874229995925565086381002479895532335410973985046377647408800333622793590169')]
    w=[point(x,y) for x,y in proposals]
    box=[C(v.x,v.y,S//10**40) for v in w]
    residual=[evp(f,w) for f in fs[:5]]
    J=[[evp(f.diff(u),box) for u in orb.variables] for f in fs[:5]]
    # mpmath only proposes an approximate inverse. All tests use integer disks.
    with mp.workdps(72):
        R=mp.inverse(mp.matrix([[mp.mpc(x.x,x.y)/S for x in row] for row in J]))
        D=[[C(int(R[i,j].real*S),int(R[i,j].imag*S)) for j in range(5)] for i in range(5)]
    for i,row in enumerate(D):
        assert sum(a*b for a,b in zip(row,residual)).hi*4 < S//10**40
        err=[disk(int(i==j))-sum(a*b for a,b in zip(row,col)) for j,col in enumerate(zip(*J))]
        assert sum(x.hi for x in err)*4 < S
    assert box[2].y>box[2].e and box[3].lo>0
    assert -24*S < 100*(box[2].x-box[2].e) and 100*(box[2].x+box[2].e) < -23*S
    print("Contraction at a nonreal U with V nonzero, maximum radius 10^-40.")
    return normalized(box)

def tables():
    B = jets.normalized(list(map(disk, [0,0,1,0,0])))
    D = jets.normalized(list(map(disk, [0,0,-1,0,0])))
    A = jets.enclosure()
    R = odd_polys(jets.companions)
    E = jets.normalized(real_representative())
    b=second()
    return A,b,B,D,R,E
A,P,B,D,R,E=tables()
r=isolate(A[0], point('-.6340338457488266', '-.6339999781083627'),12)
s=isolate(P[0], point('-.6403582891192163', '-.6401678244607617'),12)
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
def segment(X,al,others):
    p=route(X,al)
    route_b=route(B,al)
    nearby=[route(a,al*j) for a,j in others]
    Q=[]
    for v in p[0][:-1]:Q.append(v+(Q[-1] if Q else disk(0)))
    def test(t):
        sm(route_b,t)
        x,d=sm(p,t)
        f=-valr(Q,t)/d
        assert f.pos()
        for k,line in enumerate(nearby):
            y,_=sm(line,t)
            v=y*f.conj()
            assert (y-x).pos() or abs(v.y)>v.e or (-y).pos(),(k,t,x,y,v)
    return subdivide(test,ZERO,ONE)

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
def trial():
    p,q=route(P,s),route(A,s)
    Q=[]
    for v in p[0][:-1]:Q.append(v+(Q[-1] if Q else disk(0)))
    def test(t):
        sm(p,t);sm(q,t)
        x,y=angular(p,t,Q)
        u,v=angular(q,t)
        assert x[0]>0 and prod(x,v)[0]>prod(u,y)[1]
    print("rect",subdivide(test,ZERO,ONE),flush=True)
trial()

print("Oother", segment(A,r,[(P,1),(conjugate(P),1)]),flush=True)
print("Pother", segment(P,s,[(X,1) for X in (conjugate(P),conjugate(A),D)]+[(R,u) for u in UNITS]+[(E,I)]),flush=True)
def real():
    pp=[route(P,u) for u in UNITS]
    def test(t,m):
        R0=Fr(1,25)/(1+Fr(t.x,S)**9)
        y=small(R,t,R0)
        for p in pp:
            if m:
                assert small(p,t,R0).hi*1000 < 9*S
            else:outside(p,t,y,R0)
    print("R",subdivide(lambda t:test(t,True),ZERO,M),subdivide(lambda t:test(t,False),M,Fr(7,4)),flush=True)
    def eb(t):
        y=small(E,t)
        for k in (1,3):
            x=small(P,t*I**k)
            assert abs(x.y)>x.e or (x-y).pos()
    print("E",subdivide(eb,ZERO,Fr(9,10)),flush=True)
    u=C(S,-S)
    lines=[route(P,u),route(P,u*I)]
    ims=[imaginary(p) for p in lines]
    W=route(D,u)
    def outer(t):
        y=small(W,t)
        for p,ip in zip(lines,ims):outside(p,t,y,Fr(1,16),ip)
    def inner(t):
        for p in lines:assert small(p,t).hi *1000<12*S
    print("D*",subdivide(inner,ZERO,M),subdivide(outer,M,Fr(67,100)),flush=True)
real()

from pair4 import embedding
a,u,w=embedding(jets.companions.even)
F=jets.normalized([a,disk(0),u,disk(0),w])
f=isolate(F[0], point('.7961278725745032','-.2975407637537607'),12)
for alpha,p,q in [(r,A,P),(s,P,A)]:
 print("mixed R",segment(p,alpha,[(F,1),(conjugate(F),I),(q,1)] if p is A else [(F,1),(conjugate(F),I)]),flush=True)
print("mix return F",segment(F,f,[(A,1),(P,1),(conjugate(F),I),(D,1)]+[(R,j) for j in UNITS]),flush=True)
print("mix return SFbar",segment(conjugate(F),f.conj(),[(A,-I),(P,-I),(F,-I),(D,1)]+[(R,j) for j in UNITS]),flush=True)

def initial():
    from pair4 import slope
    x0=disk(0)
    roots=[small(X,x0) for X in (A,P,F)]
    for k,z in enumerate(roots):
        assert z.pos() and z.y < -z.e and 1000*z.hi < 8*S
        for y in roots[:k]:
            w=z*y.conj()
            assert w.y < -w.e
    for k,(X,q0) in enumerate(((A,r),(P,s))):
        p=route(X,q0)
        x=roots[k]
        assert (slope(p,[a[0] for a in p],x,x0)*x.conj()).pos()
    assert s.hi*100 < 91*S and f.hi*100 < 86*S
    u=C(S,-S)
    lines=[route(F,u),route(conjugate(F),u*I),route(A,u),route(P,u)]
    def inner(t):
        for p in lines:assert small(p,t).hi *1000<12*S
    def real_inner(t):
        for k in (0,1):assert small(F,t*I**k).hi *1000<9*S
    print("Inner disks for R and D* in mixed cases:",subdivide(real_inner,ZERO,M),
          subdivide(inner,ZERO,Fr(317,1000)),flush=True)

initial()



def two_signs():
    """Real E is joined to SE before adding the nonreal K31 punctures."""
    from pair4 import slope
    z=[row[::2] for row in E]  # J_E is even in q by the even/odd parametrization.
    def near(t):
        y=small(z,t)
        assert y.hi *10000 < 65*S
        assert (-slope(z,[val(a,t) for a in z],y,t)).pos()
    def other_sign(t):
        assert (small(E,t*I)-small(E,t)).pos()
    print("E pair in q^2 then q:",subdivide(near,Fr(-1,10000),Fr(1,10000)),
          subdivide(other_sign,M,Fr(9,10)),flush=True)
    for X,alpha in ((A,r),(P,s)):
        def real_test(t):
            x=small(X,t)
            y=small(E,t)
            assert abs(x.y)>x.e or (x-y).pos()
        line=route(X,alpha)
        ep=route(E,alpha)
        Q=[]
        for j in line[0][:-1]:
            Q.append(j+(Q[-1] if Q else disk(0)))
        def later(t):
            x,d=sm(line,t)
            y,_=sm(ep,t)
            u=-valr(Q,t)/d
            v=y*u.conj()
            assert u.pos() and (abs(v.y)>v.e or (y-x).pos() or (-y).pos())
        def early(t):
            for Y in (A,P,conjugate(A),conjugate(P),D):
                y=small(Y,t*alpha)
                assert y.x-y.e>65*S//10000
            for h in (alpha,I*alpha):
                assert small(E,t*h).hi*10000<65*S
        switch=Fr(3,50)
        print("Real E ray, inner and outer complex intervals:",subdivide(real_test,ZERO,Fr(9,10)),
              subdivide(early,ZERO,switch),subdivide(later,switch,ONE),flush=True)

two_signs()

def check_union(expected, total):
    """Independent count by root multiplicities, including all missing types through degree 11."""
    from itertools import combinations_with_replacement
    from math import comb
    from collections import Counter
    old, union, all_sets = [[0]*12 for _ in range(3)]
    missing = Counter()
    for k in range(12):
        for phase in combinations_with_replacement(range(1, 5), k):
            if sum(phase)>11:
                continue
            multi=sum(j>1 for j in phase)
            m=31
            weight=1
            for j,n in Counter(phase).items():
                weight*=comb(m,n)*comb(4,j)**n
                m-=n
            for z in range(8):
                for double in range(z+1):
                    w=weight*comb(7,z)*comb(z,double)*2**(z-double)
                    prev=((k<=1 and z<=3)
                          or (k in (2,3) and multi<=1 and z==0)
                          or (k==2 and multi==0 and z==1 and double==0))
                    new=((k in (4,5) and multi<=1 and z==0)
                         or (k in (2,3,4) and multi==0 and z==double==1)
                         or (k in (3,4) and multi==0 and z==1 and double==0)
                         or (k in (2,3) and multi<=1 and z in (1,2) and double==0))
                    for d in (0,1):
                        i=sum(phase)+z+double+d
                        if i>11:
                            continue
                        all_sets[i]+=w
                        if prev:
                            old[i]+=w
                        if prev or new:
                            union[i]+=w
                        elif i==4:
                            missing[phase,z,double,d]+=w
    assert all_sets==[comb(139,i) for i in range(12)]
    assert old==expected and union==total
    assert missing=={((2,2),0,0,0):16740,((),4,0,0):560}
    print("Independent union and missing profiles agree through degree 11.")

def counts():
    from math import comb
    result = [1,139,9591,437989,1802246,2374786,1372894,481186,155589,57071,11935,1085]
    add=[0]*len(result)
    for k in (2,3,4,5):
        for j in (1,2,3,4):
            c=comb(31,k)*4**(k-1)*comb(4,j)*(k if j>1 else 1)
            for d in (0,1):
                if k in (4,5):add[k-1+j+d]+=c
                if k in (3,4) and j==1:add[k+1+d]+=14*c
                if k in (2,3,4) and j==1:add[k+2+d]+=7*c
                if k in (2,3):
                    for z in (1,2):
                        if k==3 and j==1 and z==1:continue
                        if k==2 and j==1 and z==1:continue
                        add[k-1+j+z+d]+=comb(7,z)*2**z*c
    total=[x+y for x,y in zip(result,add)]
    assert comb(139,4)-total[4]==comb(31,2)*36+comb(7,4)*16==17300
    print("Added by degree:",add)
    print("Cumulative by degree:",total)
    check_union(result,total)

counts()
