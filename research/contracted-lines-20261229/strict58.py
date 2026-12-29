"""G3215--3228. Independent local tie enumeration and exact identities."""
from fractions import Fraction
from itertools import product
import sympy as s

assert __debug__
d,h,L,p,q,H,i,j,n,a,b,c,e,t,u,v=s.symbols("d h L p q H i j n a b c e t u v")
tau=d-h
S=u+(n-1)*d-h-L
g=d+h+L-p-q
assert s.expand(u+n*d-S-p-q-g)==0
N=a*e-b*c
assert s.expand(a*(c*p+e*q)-c*(a*p+b*q)-N*q)==0
assert s.expand(b*(c*p+e*q)-e*(a*p+b*q)+N*p)==0
cnt=[0]*3
def slopes(i,j,x,y):
    # Intersect each pair directly, retaining only positive integral lower ties.
    result=set()
    for num,den in ((-x,i),(-y,j),(x-y,j-i)):
        if num>0 and num%den==0:
            r=num//den
            orders=(0,x+i*r,y+j*r)
            if orders.count(min(orders))>1:
                result.add(r)
    return result

for i0 in range(1,12):
    for j0 in range(i0+1,18):
        for x,y in product(range(-34,15),repeat=2):
            orient=j0*x-i0*y
            if orient==0:
                continue
            roots=slopes(i0,j0,x,y)
            if orient>0:
                for r in roots:
                    assert y<0 and y+j0*r==0 and x+i0*r>0
                    cnt[0]+=1
                continue
            for r in roots:
                assert x<0
                if x+i0*r==0:
                    assert y+j0*r>0
                    cnt[1]+=1
                else:
                    assert x+i0*r==y+j0*r<0 and y<x
                    assert Fraction(-x,i0)>r
                    cnt[2]+=1
            if len(roots)==2:
                assert min(roots)>=1 and max(roots)>=2
print("G3215--3217: oriented integral minima, P / Q-I / Q-II",*cnt)
trials=0
for t0 in range(2,20):
    for s0 in range(1,t0):
        for q1,q2 in product(range(1,18),repeat=2):
            h0=t0*q1+s0*q2
            qf_min=h0-q1-q2+1
            assert qf_min>q1
            assert 2*qf_min+q2>q1+q2+qf_min
            trials+=1
print("G3218: disjoint divisor costs at the threshold",trials)
r,k,ell=s.symbols("r k ell")
assert s.expand(-r*p+(n-k)*tau-((n-1)*tau-L)-tau-(L-(k*tau+r*p)))==0
assert s.expand(S.subs(u,r*p)-(r*p-h)-((n-1)*d-L))==0
print("G3219--3220: logarithmic Jacobian and axis degree bounds")
Z=H+h-q
S1=(n-1)*d-Z
Z2=q+j*tau-S1-d
assert s.expand(Z2-(H-(j-1)*h-(n-j)*d))==0
assert s.expand(Z+Z2-(2*H-q-(j-2)*h-(n-j)*d))==0
assert s.expand(S1-(q+tau-p)-((n-2)*d+p-H))==0
split=uniform=0
for N0 in range(3,25):
    for M0 in range(1,N0):
        for A0 in range(1,33):
            for C0 in range(A0+1,52):
                for val in slopes(N0-M0,N0,A0-C0,-C0):
                    # For a candidate above, the lowest two come from c,
                    # a+(n-m)*l, n*l, translated by -c.
                    orders=(N0*val,A0+(N0-M0)*val,C0)
                    low=min(orders)
                    assert orders.count(low)>=2
                    if N0*A0<M0*C0:
                        assert (N0*val-low)+(C0-low)>=1
                        split+=1
                    else:
                        assert N0*val==C0 and M0*val<=A0
                        uniform+=1
print("G3221--3223: split / uniform local ties",split,uniform)
t,lam=s.symbols("t lam")
for nn in range(3,16):
    for bb in range(2,nn):
        ii=nn-bb
        f=-nn*t**(nn-1)/(bb*(t-lam)**(bb-1))
        gg=t**(nn-1)*(ii*t-nn*lam)/bb
        assert s.cancel(t**nn+f*(t-lam)**bb+gg)==0
        assert s.cancel(nn*t**(nn-1)+bb*f*(t-lam)**(bb-1))==0
print("G3224--3226: 91 explicit envelope substitutions and derivatives")
A,B,C,D=s.symbols("A B C D")
adj=s.Matrix([[A,-B],[C,-D]]).adjugate()
assert adj*s.Matrix([[1,-1,0],[1,0,1]])==s.Matrix([[B-D,D,B],[A-C,C,A]])
q1,q2=s.symbols("q1 q2")
budget=(n-1)*(u*q1-D*(q1+q2)/n)+(D+v)*q2
assert s.cancel(budget-(n-1)*(u-D/n)*q1-(v+D/n)*q2)==0
costs=0
for nn in range(3,49):
    for bb in range(2,nn):
        for ss in range(1,18):
            B0=(nn-bb)*ss
            # Weakest possible coefficient when D0 < B0.
            D0=B0-1
            assert (nn-1)*(nn*ss-D0)>nn
            costs+=1
print("G3226--3227: all three cone vectors and endpoint costs",costs)
