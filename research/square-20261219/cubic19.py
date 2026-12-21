"""Full coefficient computation for row II of the weighted leading system."""
from math import factorial, comb
from hashlib import sha256
from flint import fmpz_poly as P, fmpz_mpoly_ctx


if not __debug__:
    raise RuntimeError("Assertions required")


ctx = fmpz_mpoly_ctx.get(("v", "t", "z", "w"))
v, t, z, w = ctx.gens()
one = ctx.constant(1)


def coeff(f, variable, n):
    return ctx.from_dict({tuple(e if i != variable else 0 for i, e in enumerate(m)): c
                          for m, c in f.to_dict().items() if m[variable] == n})


def binomial(n, T, U=1):
    out = ctx.constant(0)
    for k in range(n//3+1):
        for j in range((n-3*k)//2+1):
            i = n-2*j-3*k
            mult = factorial(n)//(factorial(i)*factorial(j)*factorial(k))
            term = mult * U**i * v**j * w**k
            for a in range((n+2)//3, i+j+k):
                term *= T-a
            out += term
    return out


def sylvester(a,b):
    from functools import lru_cache
    rows=[]
    for poly in (a,b):
        line=[coeff(poly,3,k) for k in (3,2,1,0)]
        rows.extend([ctx.constant(0)]*i+line+[ctx.constant(0)]*(2-i) for i in range(3))
    @lru_cache(None)
    def det(indices):
        if not indices:
            return one
        arr=rows[6-len(indices)]
        return sum(((-1)**i*arr[j]*det(indices[:i]+indices[i+1:])
                    for i,j in enumerate(indices) if arr[j]),ctx.constant(0))
    return det(tuple(range(6)))


def bounds():
    assert binomial(9, t, 0) == 60480*w*((t-3)*v**3+w**2)
    assert binomial(10, t, 0) == 30240*v**2*((t-4)*v**3+30*w**2)
    a, b = binomial(9, t), binomial(10, t)
    f = binomial(10, z)
    g = (f-b)//(z-t)
    assert g*(z-t) == f-b and g.degrees()[2] == 5
    h = sylvester(a,b)
    # Every common root annihilates the two following linear combinations.
    C = coeff(a, 3, 3)*b-coeff(b, 3, 3)*a
    D = coeff(C, 3, 2)*a-coeff(a, 3, 3)*w*C
    linear = coeff(C, 3, 2)*D-coeff(D, 3, 2)*C
    f0, f1 = coeff(linear, 3, 0), coeff(linear, 3, 1)
    assert f0+w*f1 == linear
    # No division by f1. If f1 is zero then f0 is zero too.
    G = coeff(g, 3, 0)*f1**2-coeff(g, 3, 1)*f0*f1+coeff(g, 3, 2)*f0**2
    assert g.degrees()[3] == 2
    print("G265 degrees (v,t,z,w)", h.degrees(),G.degrees(), flush=True)
    assert h.degrees() == (15,18,0,0) and G.degrees() == (19,21,5,0)
    return h,G


def unis(g):
    ls = [[0]*(g.degrees()[0]+1) for _ in range(g.degrees()[2]+1)]
    for (i,j,k,m),cv in g.to_dict().items():
        assert j == m == 0
        ls[k][i] = cv
    return list(map(P,ls))


def interp(row, start):
    # Newton coefficients for equally spaced nodes, with exact divisions.
    out = []
    fac = 1
    right = row[0]
    last = row[-1]
    while row:
        q,r = divmod(row[0],fac)
        assert not r
        out.append(q)
        row = [b-a for a,b in zip(row,row[1:])]
        fac *= len(out)
    x = P()
    for j in reversed(range(len(out))):
        x = x*P([-j-start,1])+out[j]
    assert x(start)==right and x(start+len(out)-1)==last
    return x


def eval_at(h,G,U):
    A = unis(h.subs({"t":U}))[0]
    B = unis(G.subs({"t":U}))
    assert A.degree()==15
    vals=[]
    for k in range(76):
        a=P()
        for b in reversed(B):
            a=a*k+b
        # Restore the fixed degree of the Sylvester determinant.
        assert a
        vals.append(A.resultant(a)*A.leading_coefficient()**(19-a.degree()))
    row = interp(vals,0)
    assert row.degree()==75
    return row


def compute():
    h,G = bounds()
    degree = h.degrees()[1]*G.degrees()[0]+h.degrees()[0]*G.degrees()[1]
    assert degree == 657
    rows = [eval_at(h,G,i+11).coeffs() for i in range(degree+1)]
    raw = [interp(list(col),11) for col in zip(*rows,strict=True)]
    assert len(raw)==76 and all(p.degree()<=degree for p in raw)
    for tt in (8,777):
        assert eval_at(h,G,tt)==P([p(tt) for p in raw])
    print("G265 exact resultant: 658 x 76 grid, 2 additional rows", flush=True)
    content=raw[-1]
    for p in raw:
        content=content.gcd(p)
    norm=[p//content for p in raw]
    assert all(p==q*content for p,q in zip(raw,norm))
    print("content degree",content.degree())
    lin=[]
    nonlin=[]
    for f,mul in content.factor()[1]:
        if f.degree()==1:
            lin.append((int(f[0]),int(f[1])))
        else:
            nonlin.append((f.degree(),mul))
    assert nonlin==[(13,4)]
    assert len(lin)==12
    assert all(not (18*b <= -7*a and -3*a < 8*b) for a,b in lin)
    print("irreducible (degree, exponent)",nonlin,"linear factors",sorted(lin))
    assert norm[-1]==117649*P([-86,29])**10
    print("primitive",max(p.degree()+i for i,p in enumerate(norm)),max(map(len,norm)))
    digest=sha256(str([list(map(int,q.coeffs())) for q in norm]).encode()).hexdigest()
    print("G265 primitive array sha256", digest)
    return norm


def sign_checks(norm):
    # Replace z by t+h/q with t=p/q, then clear q**85.
    x=P([0,1])
    shifted=[sum(norm[i]*comb(i,j)*x**(i-j) for i in range(j,76))
             for j in range(76)]
    p=P([2,8])
    q=P([1,3])
    D=[]
    for j,f in enumerate(shifted):
        assert f.degree()==85-j
        D.append(sum(v*p**i*q**(85-j-i) for i,v in enumerate(f.coeffs()) if v))
    assert all(D[j].degree()==85-j for j in range(76))
    tests=0
    for j,f in enumerate(D):
        plus=f(P([12,1]))
        assert plus.degree()==85-j and all(x>0 for x in plus.coeffs())
        tests+=len(plus)
    print("G265 r>=12 positive coefficients",tests)
    # 1<=j, j >= r+2 in the application. h=q-j is at most 2r-1.
    tests=0
    for r in range(2,12,2):
        f=P([p(r) for p in D])
        for h in range(2*r):
            assert f(h)!=0
            tests+=1
    print("G265 r=2,4,6,8,10 exact integer tests",tests)


if __name__=="__main__":
    sign_checks(compute())
