"""A certified obstruction to one straight access path. Requires assertions."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(sys.argv[1]) if len(sys.argv)>1 else Path.cwd()
sys.path.insert(0,str(root.resolve() / "research" / "bounds-20261214"))
from triple5 import (C, S, jets, Fr, point, disk, small, ZERO, ONE, route, isolate, val)
from pair4 import sp, shift, ceil

e=jets.companions.even
U=e.U
center=["0.577465181397032254102273261348141508449612977178728212300517937806314584879534995168828084","0.128967296408223608104102138017112320236196631373301371755825414238917092047175619767425918","0.281320804238533700463973711475994650262738012518904999821796282244217868241","1.03135260387461286456662286261544032500920449451791464282995787839645117125"]
def make(center):
    x,y,b,c=center
    u = isolate([disk(int(n)) for n in reversed(e.Kp.all_coeffs())], point(x,y), 63)
    X = val([disk(Fr(int(m.p),int(m.q))) for m in reversed(sp.Poly(e.square,U).all_coeffs())],u)
    a = isolate([-X,disk(0),disk(1)],point(b,c),53)
    w = -a*(4*a*a-27*u*u+18*u+9)/(54*(u-1))
    assert u.y > u.e
    return jets.normalized([a,disk(0),u,disk(0),w])


G=make(center)
B=jets.normalized(list(map(disk,[0,0,1,0,0])))
r=isolate(G[0],point('1.0149115999413543','.9207929318705395'),10)
alpha=route(G,r)
beta=route(B,r)

def local(p,mid):
    return [shift(row,disk(mid)) for row in p]

def propagate(p,left,right,z,mid=ZERO,depth=0):
    c=C(z.x,z.y)
    t=C(disk((left+right)/2-mid).x,0,disk((right-left)/2).x+3)
    try:
        a=shift([val(row,t) for row in p],c)
        assert a[1].lo>0
        rad=max(3*z.e,ceil(2*S*a[0].hi,a[1].lo))+4
        rr=Fr(rad,S)
        assert a[0].hi+sum(u.hi*rr**j for j,u in enumerate(a) if j>=2)<rr*a[1].lo
        u=shift([val(row,disk(right-mid)) for row in p],c)
        h=C(0,0,rad)
        for _ in range(6):
            h=-u[0]/val(u[1:],h)
        assert 8*h.e<rad
        return c+h,1
    except AssertionError:
        if depth>=30: raise
        m=(left+right)/2
        w,n=propagate(p,left,m,z,mid,depth+1)
        y,k=propagate(p,m,right,w,mid,depth+1)
        return y,n+k

c0=small(G,disk(0))
for lo,hi,m in [(ZERO,Fr('.6'),ZERO),(Fr('.6'),Fr('.80'),Fr('.8')),(Fr('.8'),Fr('.93'),Fr('.9')),(Fr('.93'),Fr('.947'),Fr('.95')),(Fr('.947'),Fr('.948'),Fr('.95')),(Fr('.948'),ONE,ONE)]:
    p=local(alpha,m) if m else alpha
    c0,n=propagate(p,lo,hi,c0,m)
    print(hi,c0,n,flush=True)

    if hi==Fr('.947'):X=c0
    if hi==Fr('.948'):Y=c0
assert c0.hi*100000<S
last=small(local(alpha,ONE),disk(0),Fr(1,100000))
assert last.lo==0

m=Fr('.95')
a=local(alpha,m)
b=local(beta[1:],m)  # remove the exact factor h
T=C(disk('-.0025').x,0,disk('.0005').x+3)
Z=small(b,T,Fr(1,3000))
cc=point('.000114','.000392')
p=shift([val(q,T) for q in a],cc)
rr=Fr(1,25000)
assert p[0].hi+sum(v.hi*rr**k for k,v in enumerate(p) if k>=2)<rr*p[1].lo
assert (X-cc).hi*25000<S and (Y-cc).hi*25000<S
ratio=Z/C(cc.x,cc.y,S//25000)
print("real part of blocker ratio",ratio)
assert ratio.pos() and (disk(1)-ratio).pos()
for x,t in ((X,'-.003'),(Y,'-.002')):
    w=small(b,disk(t),Fr(1,3000))/x
    print("end ratio",w)
    assert (-w.y if t=='-.003' else w.y)>w.e
print("Verified interior obstruction by another B height.")
