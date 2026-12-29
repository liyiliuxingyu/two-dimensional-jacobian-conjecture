"""Lift the two reduced equations using Laurent polynomials in u = 1 + sign*z."""
from math import comb

class L(dict):
    def __init__(self, data=0):
        if isinstance(data,int): data={0:data}
        super().__init__({i:a % mod for i,a in data.items() if a%mod})
    def __add__(self,g):
        g=L(g)
        for i,a in self.items():g[i]=g.get(i,0)+a
        return L(g)
    __radd__=__add__
    def __mul__(self,g):
        d={}
        for i,a in self.items():
            for j,b in L(g).items():d[i+j]=d.get(i+j,0)+a*b
        return L(d)
    __rmul__=__mul__
    def __neg__(self):return self*(-1)
    def __sub__(self,g):return self+(-g)
    def __rsub__(self,g):return g+(-self)
    def der(self):return L({i-1:i*a for i,a in self.items()})
    def one_inverse(self):
        r=1-self
        assert all(a%3==0 for a in r.values())
        b=L(1)
        for _ in range(prec-1):b=b*r+1
        assert b*self==L(1)
        return b

def lift(m,a):
    global mod,prec
    prec=a
    mod=3**a
    sg=2*m-3
    u=L({1:1});v=L({-1:1});z=sg*(u-1)
    w=1+3*m*(1-v)
    s=z*L({3*m:1})
    def e(f):return (u-1)*f.der()
    def E(f):return m*w.one_inverse()*e(f)
    def residual(f):
        H=v*((1-E(f))*v).one_inverse()
        h=s*H
        for _ in range(2*m-1):h=H*E(h)
        return f+sg*h
    f=z
    for i in range(1,a):
        r=residual(f)
        assert all(x%3**i==0 for x in r.values())
        f=f-(r-sg*z*(e(e(r))-e(r)))
    assert not residual(f)
    assert sum(f.values())%mod==0
    return f,w

def certificate(r):
    a=2*r+2
    sg=2*r-3
    f,w=lift(r,a)
    # Independently supplied Laurent polynomials, as listed in the paper.
    lo,table={
       1:(-12,[54,27,0,54,27,0,9,36,18,78,39,30,43,77,51,6,18]),
       2:(-16,[243,162,243,324,621,513,0,108,81,675,180,423,639,231,78,
               630,8,175,486,129,693,0,324,324])}[r]
    assert f==L(dict(enumerate(table,lo)))
    g=f*w*L({6*r:1})
    neg=L({i:b for i,b in g.items() if i<0})
    assert neg==({-6:54,-5:27,-3:54,-2:27,-1:54} if r==1
                 else {-3:405,-2:486})
    assert max(g)==(10 if r==1 else 19)
    block=3**((5 if r==1 else 8)+2-a)
    assert block-2>max(g)
    # n = q*block-2. Only the principal part of g contributes.
    from math import factorial
    for i,b in neg.items():
        k=-i-1
        assert k<=5
        d=factorial(k)
        while d%3==0:
            d//=3
        assert (b*block)%(mod*(factorial(k)//d))==0
    S=sum(b*comb(1,-i-1)*(-1)**(-i-1) for i,b in neg.items())%mod
    assert S==mod//3
    print('case',r,'mod',mod,'u-powers',lo,'to',max(f))
    print('f',table)
    print('principal',sorted(neg.items()),'max',max(g),'S',S)
    return f,w

if __name__=='__main__':
    for r in (1,2):
        certificate(r)
