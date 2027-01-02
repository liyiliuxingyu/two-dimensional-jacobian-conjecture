"""Compute both products of each possible exceptional factor with each residual factor."""
from flint import fmpz_poly
from seven69 import P,U4,W4,U5,W5,b,h,S,exceptional,quotient


def evaluate(f,g):
    """Interpolate the full integer resultant in h from degree+1 consecutive samples."""
    m,n=f.degrees()[0],g.degrees()[0]
    dh=n*f.degrees()[2]+m*g.degrees()[2]
    db=n*f.degrees()[1]+m*g.degrees()[1]
    samples=[]
    for i in range(2,dh+3):
        a=f.subs({"h":i})
        b0=g.subs({"h":i})
        assert (a.degrees()[0],b0.degrees()[0])==(m,n)
        v=a.resultant(b0,0)
        assert v.degrees()[1]<=db
        samples.append(v.to_dict())
    out={}
    for k in range(db+1):
        data=[d.get((0,k,0,0),0) for d in samples]
        poly=fmpz_poly([])
        basis=fmpz_poly([1])
        for i in range(dh+1):
            c,r=divmod(data[0],basis(i+2))
            assert not r
            if c:poly+=basis*c
            basis=basis*fmpz_poly([-i-2,1])
            data=[v-u for u,v in zip(data,data[1:])]
        for i,c in enumerate(poly.coeffs()):
            if c:out[0,k,i,0]=c
    return S.from_dict(out)


def obtain(emit=False):
    z,t=b.n,h.n
    E0,E3=exceptional()
    pairs=[]
    for form,eb,ec,eh,extra,E in [(U4,22,35,1,8,E0),(W4,26,40,1,8,E3),
                                  (U5,33,41,2,10,E0),(W5,31,46,2,10,E3)]:
        f=evaluate(P,form)
        d=z**eb*(4*z-1)**ec*t**7*(3*t-1)**eh*(3*t+1)**extra
        v=quotient(f,d*E)
        from math import gcd
        content=gcd(*(int(c) for c in v.coeffs()))
        if v.leading_coefficient()<0:
            content=-content
        q=quotient(v,S.constant(content))
        pairs.append(q)
        if emit:
            print(eb,ec,eh,extra,content,tuple(q.degrees()[1:3]),len(q.coeffs()))
    K4,L4,K5,L5=pairs
    assert K4==L4 and K5==L5
    assert K4.degrees()==(0,35,61,0) and K5.degrees()==(0,49,86,0)
    return K4,K5

def aspoly(p):
    db,dh=p.degrees()[1:3]
    dd=p.to_dict()
    A=[fmpz_poly([dd.get((0,i,j,0),0) for j in range(dh+1)]) for i in range(db+1)]
    lead=A[-1](fmpz_poly([2,1]))
    assert lead[0]>0 and min(lead.coeffs())>=0
    return A


def result(q,A,B):
    a=fmpz_poly([f(q) for f in A])
    b=fmpz_poly([f(q) for f in B])
    assert a.degree()==35 and b.degree()==49
    return a.resultant(b)


def first(v):
    while v:
        yield v[0]
        v=[b-a for a,b in zip(v,v[1:])]


def main():
    K4,K5=obtain(True)
    A,B=aspoly(K4),aspoly(K5)
    D=35*86+49*61
    assert D==5999
    print("Both leading coefficients positive on h >= 2")
    base=128
    v=[result(q,A,B) for q in range(2,base+D+1)]
    assert all(v)
    print("All evaluations nonzero. Last negative input",max(i+2 for i,z in enumerate(v) if z<0))
    tail=list(first(v[base-2:]))
    assert len(tail)==D+1 and min(tail[:5829])>0 and not any(tail[5829:])
    print("Base",base,"positive differences",sum(k>0 for k in tail))
    print("Last nonzero index",max(i for i,x in enumerate(tail) if x))
    print("Value at base modulo 1000000007",tail[0]%1000000007)


if __name__=="__main__":
    main()
