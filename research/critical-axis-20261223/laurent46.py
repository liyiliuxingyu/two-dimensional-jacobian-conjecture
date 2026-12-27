"""Lift the dyadic universal equation directly in Laurent polynomials.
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
z={1:1,0:-1}
zw={2:1,1:-1}
bigw={0:5,-1:-4}

def ez(p):
    return mul(z,{i-1:x*i for i,x in p.items() if i})

def residual(p):
    def op(a):
        return mul(inv,ez(a))
    d=op(p)
    b=add(one,scalar(-1,d))
    return add(mul({-3:1},p,b,b,b), scalar(-1,mul(zw,add(b,op(d)))))

def lift(a):
    global mod,inv
    mod=1<<a
    r={-1:4,0:-4}
    inv=one
    for _ in range(a):
        inv=add(one,mul(r,inv))
    assert mul(inv,bigw)==one
    p=zw
    for j in range(1,a):
        v=residual(p)
        assert all(x%(1<<j)==0 for x in v.values())
        m={i:(x>>j)&1 for i,x in v.items()}
        l=add(m,mul(z,ez(m)))
        b={i:1<<j for i,x in l.items() if x%2}
        assert max(map(abs,b),default=0)<=28*j-12
        p=add(p,b)
    assert not residual(p)
    return mul(p,bigw)

def verify():
    for a in range(1,14):
        b=lift(a)
        print("a min max terms",a,min(b),max(b),len(b))
        assert {i:x%2 for i,x in b.items() if x%2}=={1:1,2:1}
        if a>=2:
            assert max(map(abs,b))<=28*(a-1)
    count=0
    for m in (1,3,5,7,9,11):
        j0=(m-1).bit_count()+(4*m).bit_count()-(5*m-1).bit_count()
        for r in (3,4,5):
            k=r+j0
            u=(10*k-1).bit_length()
            d=1<<u
            b=lift(k+1)
            # Evaluate the low binomial coefficient without any universal-series recurrence.
            target=3*d+1
            v=sum(x*comb(4*d-4+h,target) for h,x in b.items())%2
            assert v==1
            count+=1
    print("Unique minimum tests",count)

if __name__=="__main__":
    verify()
