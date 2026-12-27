"""Lift the ternary universal equation directly in Laurent polynomials.
All operations reduce coefficients at a specified positive modulus.
"""
from math import comb

def clean(p):
    return {i:x%mod for i,x in p.items() if x%mod}

def add(*args):
    a={}
    for p in args:
        for i,x in p.items():
            a[i]=a.get(i,0)+x
    return clean(a)

def mul(*args):
    a={0:1}
    for p in args:
        b={}
        for i,x in a.items():
            for j,y in p.items():
                b[i+j]=b.get(i+j,0)+x*y
        a=clean(b)
    return a

def scalar(b,p):
    return clean({j:b*x for j,x in p.items()})

one={0:1}

def ez(p):
    return mul({1:1,0:-1},{i-1:x*i for i,x in p.items() if i})

def residual(p):
    def op(a):
        return scalar(r,mul(inv,ez(a)))
    b=2*r-1
    g=add(one,scalar(-1,op(p)))
    a=mul(z,{3*r:1})
    for j in range(b):
        a=add(mul(g,op(a)),scalar(-2*j-1,mul(a,op(g))))
    return mul({-2*b-1:1},add(mul(p,*([g]*(2*b+1))),scalar(sigma,a)))

def lift(precision):
    global mod,inv,z,sigma,bigw
    mod=3**precision
    sigma=2*r-3
    z={1:sigma,0:-sigma}
    bigw={0:1+3*r,-1:-3*r}
    u={0:-3*r,-1:3*r}
    inv=one
    for _ in range(precision):
        inv=add(one,mul(u,inv))
    assert mul(inv,bigw)==one
    p=z
    for j in range(1,precision):
        v=residual(p)
        assert all(x%(3**j)==0 for x in v.values())
        m={i:(-x//3**j)%3 for i,x in v.items()}
        l=add(m,scalar(-sigma,mul(z,add(ez(ez(m)),scalar(-1,ez(m))))))
        b={i:3**j*(x%3) for i,x in l.items() if x%3}
        assert max(map(abs,b),default=0)<=66*j-32
        p=add(p,b)
    assert not residual(p)
    return mul(p,bigw)

def v(x):
    assert x>0
    a=0
    while x%3==0:
        x//=3
        a+=1
    return a

def coefficient(e,u,m):
    q=2//r
    k=e-u+v(comb((6+q)*m-1,q*m-1))
    d=3**u
    assert u<=e-2 and 70*k<=d
    b=lift(k+1)
    n=q*m*3**e-d+1
    res=0
    low=[]
    # Use all Laurent terms, reducing the binomial once per unit of j.
    for h,x in b.items():
        J=3*r*(d-1)+h
        assert 0<=J<n
        M=6*m*3**e
        if x%3:
            for j in (2*d+1,5*d+1):
                if j<=J and comb(J,j)%3:
                    l=n-j
                    low.append((h,j,(-1)**l*(l//(3*d))%3))
        # Coefficient in (1+sigma*z)^(J-M), via the negative binomial.
        res=(res+x*(-sigma)**n*comb(M-J+n-1,n))%mod
    assert res and v(res)==k
    assert len(low)==r and len({w for h,j,w in low})==1
    print("r m e u n valuation low",r,m,e,u,n,k,low)

if __name__=="__main__":
    for r in (1,2):
        for a in (2,4,6,8,10):
            b=lift(a)
            print("r a min max terms",r,a,min(b),max(b),len(b))
        for m in (1,2,4,5):
            coefficient(8,6,m) if m==4 else coefficient(7,5,m)
