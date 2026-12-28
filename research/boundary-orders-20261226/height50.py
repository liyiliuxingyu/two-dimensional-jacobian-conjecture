"""Exact tests of G2147–G2173 on a rational family and weighted trees.
No assertion of global polynomiality is made. No numerical roots are used.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from collections import Counter
from sympy import Matrix, Rational, symbols, diff, cancel

def plus(t,x,n):
    if n:
        t[x]+=n

def period(h,phi,c):
    d=phi*h
    A=d.denominator*phi
    assert A.denominator==1
    A=int(A)
    return A//gcd(A,c)

def from_tree(b,m,n,D,h,match=None):
    # At the central node the zero leaf has m labels.
    # Each nonzero leaf has n equal labels.
    K=m+(b-1)*n
    d=(b-1)*D
    cap=b*D*K
    threshold=F(b-1,m)
    ns=gcd(m,b-1)
    assert not match or h==threshold
    result=Counter()
    if h is None:
        return result
    if h<threshold:
        phi=cap/(1+(m+b*n)*h)
        plus(result,(phi*h,phi),cap)
    elif h>threshold:
        phi=(D*K)/(1+n*h)
        plus(result,(h*phi,phi),b*(D*K))
    else:
        # match = infinity means the central height itself.
        prop=F(ns,m) if match else F(0)
        assert (b*D*m*prop).denominator==1
        plus(result,(F(d),F(D*m)),cap-int(b*D*m*prop))
        if match and match!="infinity":
            phi=b*D*m/(1+m*match)
            plus(result,(match*phi,phi),b*D*ns)
    return result

def by_elimination(b,m,n,D,h,c,match=None):
    # First solve L^K=T/W^n, then z^b=1+W L^(b-1), Y^D=z/L.
    # The periods are computed from the three successive radicals.
    if h is None:
        return Counter()
    K=m+(b-1)*n
    out=Counter()
    a=(1+n*h)/K
    t=h-(b-1)*a
    # Exactly those phases with multiplier exp(2 pi i j(b-1)/K)=1 cancel.
    cancel_count=sum((j*(b-1))%K==0 for j in range(K)) if match else 0
    phases=[(K-cancel_count,min(F(0),t/b),max(F(0),t))]
    if match and match!="infinity":
        phases.append((cancel_count,(match-h)/b,F(0)))
    for number,vz,tail in phases:
        if not number:
            continue
        vy=(a+vz)/D
        vz0=(b-1)*D*vy+vz+tail
        depth=vz0/vy
        phi=1/vy
        count=number*b*D
        r=lcm((c*a).denominator,(c*vz).denominator,(c*vy).denominator)
        assert count%r==0
        assert period(vz0,phi,c)==r
        plus(out,(depth,phi),count)
    return out

def test_family():
    cases=fracs=cycles=pts=0
    angles=Counter()
    for b,m,n,D in product(range(2,8),range(1,10),range(1,7),range(1,8)):
        if gcd(m,n)>1 or D%n:
            continue
        d=(b-1)*D
        H=F(b-1,m)
        cap=b*D*(m+(b-1)*n)
        for h,match in [(None,None),(H,None),(H,"infinity"),
                        (H,H+F(1,3)),(H,2*H),(H,H+F(7,5)),
                        (H/2,None),(H/3,None),(H+F(1,4),None),
                        (F(1),None),(F(2,3),None),(F(7,2),None)]:
            c=h.denominator if h else 1
            if isinstance(match,F):
                c=lcm(c,match.denominator)
            p=from_tree(b,m,n,D,h,match)
            q=by_elimination(b,m,n,D,h,c,match)
            assert p==q,(b,m,n,D,h,c,match,p,q)
            if h is None:
                omitted=b*(d*n+D*m)
            else:
                omitted=(b*D*gcd(m,b-1) if match=="infinity" else 0)
            assert sum(p.values())+omitted==cap
            # G2143b: independent total order, in T^{-1} units.
            mu=F(1)
            if h is None:
                mu+=m*H-b
            else:
                mu+=b*n*h
                k=gcd(m,b-1) if match else 0
                mu+=(m-k)*min(H,h)
                mu+=(-F(k,m) if match=="infinity" else k*(match or 0))
            assert sum(count/phi for (_,phi),count in p.items())==mu
            for (depth,phi),count in p.items():
                r=period(depth/phi,phi,c)
                assert count%r==0
                pts+=count
                cycles+=count//r
                fracs+=int(depth.denominator>1)
                angles[r]+=1
            cases+=1
    print("rational charts and targets",cases,"ordinary sheets",pts,
          "cycles",cycles,"fractional depths",fracs,"max period",max(angles))

def exact_differential():
    Y,z=symbols("Y z")
    for b,m,n,D in [(2,1,1,1),(3,4,1,1),(4,3,2,2),(5,2,3,3),(7,4,3,6)]:
        d=(b-1)*D
        l=z/Y**D
        T=l**m*(z**b-1)**n
        W=(z**b-1)/l**(b-1)
        J=(diff(T,Y)*diff(W,z)-diff(T,z)*diff(W,Y))/T
        assert cancel(J+b*D*(m+(b-1)*n)*Y**(d-1))==0
    print("symbolic log-Jacobians",5)

def exact_trees():
    # Split ordered lists into two sublists. Scale the terminal
    # lengths to satisfy K m = N 1 for the given integer masses.
    trees=points=0
    for n in range(2,8):
        for cut in range(1,n):
            for scale in range(1,7):
                m=Matrix([1+(scale*i+i**2)%7 for i in range(n)])
                Q=Matrix(n,n,lambda i,j: scale+int((i<cut)==(j<cut)))
                assert Q==Q.T
                N=1+max(Q*m)+scale
                for i in range(n):
                    Q[i,i]+=Rational(N-(Q*m)[i],m[i])
                assert list(Q*m)==[N]*n
                L=Q.inv()
                assert all(L[i,j]<0 for i in range(n) for j in range(n) if i!=j)
                for i in range(n):
                    for h in [Rational(scale,2),scale,scale+1,(scale+1+Q[i,i])/2]:
                        k=Matrix([min(h,Q[j,i]) for j in range(n)])
                        a=L*k
                        assert min(a)>0 and sum(a)==(m.T*k)[0]/N
                        points+=1
                trees+=1
    print("exact contact matrices",trees,"interior points",points)

if not __debug__:
    raise RuntimeError("Enable assertions")
exact_differential()
exact_trees()
test_family()
