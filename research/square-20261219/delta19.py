"""The second reverse condition determines delta. All comparisons are exact."""
import determinant19 as d
from flint import fmpz_mat as M, fmpq_mat as Q, fmpz_poly as P
from math import prod

if not __debug__:
    raise RuntimeError('Assertions required')
T=P([0,1])

def last(order):
    # [k^i](B/B0)^z, multiplied by 10! and zden^10.
    u=4-T if order==4 else 3*T-2
    v=1 if order==4 else 2
    e= -1 if order==4 else 2
    a=11-order
    arr={}
    for i,fac in [(10,5*e),(9,-10*(a-order*T))]:
        for m,p in d.F[i].items():
            j=(i+order-1)//order
            b=prod(u-v*k for k in range(j))
            f=b*sum(x*u**k*v**(10-j-k) for k,x in enumerate(p.coeffs()))
            arr[m]=arr.get(m,0)+f*fac
    assert all(h.degree()<=10-d.cost(m) for m,h in arr.items() if h)
    return arr

def evalt(t,g):
    proj,std,det=d.projection(t)
    pos={m:i for i,m in enumerate(proj)}
    b=M(d.rank,len(pos))
    for i,m in enumerate(std):
        for h,p in g.items():
            b[i,pos[d.add(m,h)]]=p(t)
    f=det*(Q(b)*Q(list(proj.values()))).det()
    assert f.denominator==1
    return f.numerator

def check(order):
    lead=d.configure(order)
    g=last(order)
    deg=lead.degree()+10*d.rank
    p=d.interp([evalt(t,g) for t in range(d.start,d.start+deg+1)],d.start)
    assert evalt(0,g)==p(0)
    assert p.degree()==deg
    fac=p.factor()[1]
    linear=[]
    other=[]
    for f,m in fac:
        if f.degree()==1:
            a,b=int(f[0]),int(f[1])
            assert b>0
            if order==4:
                assert not (7*b < -4*a and -5*a <= 9*b)
            else:
                assert not (18*b <= -7*a and -3*a < 8*b)
            linear.append((a,b,m))
        else:
            other.append((f.degree(),m))
    assert sorted(other)=={4:[(2,1),(121,1)],3:[(77,1)]}[order]
    print("delta determinant degree",deg,"linear",sorted(linear))
    print("other irreducible factors (degree, exponent)",sorted(other))
    # Also show absence of integer roots after direct substitution.
    a=11-order
    p0=P([2,a])
    q0=P([1,order])
    G=sum(x*p0**i*q0**(deg-i) for i,x in enumerate(p.coeffs()))
    print("r polynomial degree",G.degree())
    for k in (1,2,4,8,16,32,64,128,256,512,1024):
        s=G(P([k,1]))
        if all(u*s[0]>0 for u in s.coeffs()):
            assert all(G(i)!=0 for i in range(1,k))
            print("constant sign from",k,"earlier positive integers nonzero")
            break
    else:
        raise AssertionError("no shift")


def extra():
    # Direct full weighted determinants at the first r+1 layers for five remaining r.
    d.configure(3)
    rows=[r for i in range(25) for r in d.choices(i)[2]]
    piv=[m for i in range(25) for m in d.choices(i)[0]]
    free=[m for i in range(25) for m in d.choices(i)[1]]
    col=piv+free
    assert len(col)==61
    for r in (2,4,6,8,10):
        p=8*r+2
        q=3*r+1
        for j in range(1,r+2):
            mat=M(61,61)
            for i,(n,m) in enumerate(rows+[(10,m) for m in free]):
                y=p if i<len(rows) else 11*r+3-j
                for h,f in d.F[n].items():
                    mat[i,col.index(d.add(m,h))]=sum(x*y**j*q**(6-j) for j,x in enumerate(f.coeffs()))
            assert mat.det()
    print("G273 all 35 extra coefficient tests for r=2,4,6,8,10 passed")


if __name__=="__main__":
    for o in (3,4):
        check(o)
    extra()
