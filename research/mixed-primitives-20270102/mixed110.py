"""Mixed adjacent primitives: symbolic equalities and bounded checks."""
from fractions import Fraction as R
import sympy as sy

def primitives():
    k,h,n,H,N,t,U,V=sy.symbols("k h n H N t U V",nonzero=True)
    # theta^k=h/n, with H=h', N=n', V=U'.
    def der(f):
        return (f.diff(h)*H+f.diff(n)*N+f.diff(U)*V+
                f.diff(t)*t*(H/h-N/n)/k)
    b=2-1/k
    d=lambda s:h*V-s*H*U-h*N*U/(k*n)
    eqs=[der(t*U/h**2)-t*d(b)/h**3,
         der(t*U/h**3)-t*d(b+1)/h**4,
         der(U/h**3)-(h*V-3*H*U)/h**4,
         der(U/t/h**2)-(h*V-(2+1/k)*H*U+h*N*U/(k*n))/t/h**3]
    assert all(sy.cancel(z)==0 for z in eqs)
    p=h*der(h*U)-(b+1)*H*h*U-h*N*h*U/(k*n)
    assert sy.cancel(p-h*d(b))==0
    print("four primitive derivatives and the shift checked symbolically")

def two_roots():
    x,k=sy.symbols('x k')
    h=x-1
    a=k**2/(k-1)/(2*k-1)
    b=-k/(k-1)
    U=a*x**2+b*x
    assert sy.cancel(h*U.diff(x)-(2-1/k)*U-h*U/(k*x))==1
    assert U.subs(x,0)==0 and sy.cancel(U.subs(x,1)+k/(2*k-1))==0
    T=sy.symbols("T")
    x1=1+1/T
    assert sy.cancel(x1.diff(T)*(x1-1)**(-3))==-T
    print("single high and single low: exact quadratic primitive and reversed Jacobian")

def bounds():
    rows=zero=pole=0
    for k in range(3,31):
        for j in range(1,k-1):
            for s in range(2,k):
                for m in range(1,s):
                    d=R(m,s)
                    if k*d<=j:continue
                    e=(k*d)//1-j
                    f=((k+1)*d)//1-j
                    eps=(2*d)//1
                    M=max(0,2*f-2,2*e-2+eps)
                    assert 0<=e<=f<=e+1 and 0<=M<=2*e
                    if e==0:
                        assert M==0
                        zero+=1
                    if f>=2:pole+=1
                    rows+=1
    print("order samples, e=0, possible numerator pole",rows,zero,pole)
    small=[(r,m,n) for r in range(2,4) for m in range(1,4) for n in range(1,4)
           if m*n==1 and m*r<3]
    assert small==[(2,1,1)]
    print("k=3 low (r,m/3,rd)",small)
    cand=[(R,D) for D in range(51) for R in [3*D+1] if R<=2*D+2]
    assert cand==[(1,0),(4,1)]
    print("through D=50",cand)

if __name__=="__main__":
    primitives()
    two_roots()
    bounds()
    print("PASS - identities and finite checks, not a classification of Keller pairs")
