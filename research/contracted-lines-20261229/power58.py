"""G3193--3214. Symbolic identities and finite checks of local order rules."""
from itertools import combinations, product
import sympy as s

assert __debug__
x,y,d,h,n,i,j,b,c,t,u,v,D,U,V=s.symbols("x y d h n i j b c t u v D U V")
a0,a1,a2,b0,b1,b2=s.symbols("a0 a1 a2 b0 b1 b2")
m0,m1,m2=s.symbols("m0 m1 m2")
det=(a1-a0)*(b2-b0)-(a2-a0)*(b1-b0)
tied=det.subs({a1:a0+(m0-m1)*t,a2:a0+(m0-m2)*t})
assert s.expand(tied-t*((b1-b0)*(m2-m0)-(b2-b0)*(m1-m0)))==0
print("G3194, G3205: determinant for three equal orders, with a moving origin")

checked=triple=0
for ms in product(range(6),repeat=3):
    if min(ms)>0:
        continue
    for aa in product(range(7),repeat=3):
        if min(aa)>0:
            continue
        for e in range(1,6):
            w=[a+m*e for a,m in zip(aa,ms)]
            lo=min(w)
            if len({m for m,z in zip(ms,w) if z==lo})<2:
                continue
            S=lo-e
            assert S>=0
            for a,m in zip(aa,ms):
                assert a+max(m-1,0)*e>=S
                assert a+m*e-S>=e
                if m==0:
                    assert a-S>=e
                if m==max(ms)>0 and ms.count(m)==1 and a>0:
                    assert a+(m-1)*e-S>=a+e
            checked+=1
            triple+=int(w.count(lo)==3)
print("G3205--3206, G3212: fixed-slope tests and full ties",checked,triple)
n,b,i=s.symbols("n b i",integer=True,positive=True)
Z=t**i*(1-n*D)/(b*D)
H=t**n*(i*D-1)/(b*D)
assert s.powsimp(s.expand((t**n+Z*t**b+H).subs(n,b+i)))==0
J=n*t**(n-1)+b*Z*t**(b-1)
assert s.simplify((J-t**(n-1)/D).subs(n,b+i))==0
print("G3198: equation and partial derivative at the recovered coefficients")
count=0
for N in range(2,32):
    for I in range(1,N):
        B=N-I
        for e in range(1,26):
            for a in range(1,N*e+1):
                C=I*e-a
                A=N*e-a
                assert I*A-N*C==B*a
                if C>0 and A>C:
                    assert N*C<I*A
                    count+=1
                if C==0:
                    assert A==B*e and B*a==I*A
print("G3201: finite first-class positive orders",count)
# Relative chart formula at U/V. The factor V survives.
f=s.Function("f")(u)
for N in range(2,21):
    assert s.simplify(s.diff(V**N*f.subs(u,U/V),U)-V**(N-1)*s.diff(f,u).subs(u,U/V))==0
    assert s.cancel(V**(N-1)*(V/D)-V**N/D)==0
    assert s.cancel(V**(N-1)/D-V**N/D)!=0
tau=d-h
rhs=-(j-1)*tau+x+(x+j*tau)
good=2*(d-(h-x))+h-d-2
bad=2*(0-(h-x))+h-d-2
assert s.expand(rhs-good)==2
assert s.expand(rhs-bad)==2*d+2
print("G3208: chart factor V retained; correct bound 2, spurious bound 2*d+2")
# Homogeneous dual parametrization, several nonprimitive choices included.
for N in range(2,12):
    for K in (1,2,3):
        forms=s.Matrix([1+t**(N*K),t**K+t**(N*K),2+t**K])
        dual=forms.cross(forms.diff(t))
        assert all(s.expand(a)!=0 for a in dual)
        assert s.expand(forms.dot(dual))==s.expand(forms.diff(t).dot(dual))==0
print("G3210: 30 dual parametrizations, including base changes")
tested=0
for ms in product(range(5),repeat=3):
    if min(ms)>0:
        continue
    for z in range(1,6):
        for l0,l1,l2 in combinations(range(15),3):
            w=[a-m*z for a,m in zip((l0,l1,l2),ms)]
            if w.count(max(w))!=3:
                continue
            assert 0==ms[0]<ms[1]<ms[2]
            assert (l1-l0)*ms[2]==(l2-l0)*ms[1]
            tested+=1
print("G3211, G3213: integral three-term balances",tested)
L,p,q,r,R,l0=s.symbols("L p q r R l0")
S=l0+(n-r)*d-h-R
assert s.expand(S+(2-n)*h-l0-((n-1)*tau-(R+(r-1)*d)))==0
left=2*((n-1)*tau-L)+tau-2
right=(2*n-i-j-1)*tau+(i+j)*tau-p-q
assert s.expand(left-right-(p+q-2-2*L))==0
print("G3214: both degree identities, including U^(r-1)")
