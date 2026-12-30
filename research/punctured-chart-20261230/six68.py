"""Eliminate the top six levels in G4079. All operations over Q and Q(h,t)."""
from functools import cache
from math import comb
import sympy as sp
from sympy.polys.fields import field

K, h, t = field("h,t", sp.QQ)
b = t**2/(4*t-1)
n = 3*h+1
alpha, beta = 4*h/3, (4*h-1)/3


@cache
def coefficient(row, j, k):
    """[X^(n-k)] of A/F^j (row 0) or B/F^j (row 1)."""
    assert 0 <= row <= 1 and j >= 0 and k >= 0
    if not j and not k:
        return b if not row else b*(2*t-1)
    if not j and k == 1:
        return -2*b if not row else 2*b-t
    theta = (alpha-1 if not row else beta)-j
    if k >= 2:
        u = n+2-k
        return (u*coefficient(row,j,k-2)-(theta+1-u)*coefficient(row,j,k-1))/(b*(2*theta+2-u))
    p = theta+1
    s1 = n*coefficient(row,j-1,0)
    s2 = (2*p-n+1)*coefficient(row,j-1,1)
    z1 = (2*b*s2-s1)/(4*b-1)
    z2 = (2*s1-s2)/(4*b-1)
    if k == 1:
        return z1/p
    return coefficient(row,j-1,0)-(z1+b*z2)/p


def series_term(row,j,a,k):
    return sum(comb(a,m)*t**m*coefficient(row,j,k+m) for m in range(a+1))


def binomial(x,k):
    result = K.one
    for i in range(k):
        result *= (x-i)/(i+1)
    return result


def level(i,k,c=K.zero,z3=K.zero,z4=K.zero):
    """Coefficient n-k in Z_i divided by c0*alpha*l; c2=c5=0."""
    result = K.zero
    for base, scale, row, j in [
        (0,1/alpha,0,-1),(1,K.one,1,0),(3,z3,0,0),(4,z4,1,1)
    ]:
        if not scale or base>i:
            continue
        for v in range((i-base)//2+1):
            u = i-base-2*v
            p = alpha-K(base)/3
            prefactor = scale*binomial(p,u+v)*comb(u+v,v)*(c**v if v else 1)
            result += prefactor*series_term(row,j+u+v,u,k)
    return result


def rows():
    assert coefficient(0,0,2) == 1
    assert all(level(1,k)==0 for k in [0,1])
    c = -level(2,2)
    assert c == (18*h*t-5*h+12*t-2)/6
    assert all(level(2,k,c)==0 for k in [0,1,2])
    z3 = -level(3,2,c)
    assert level(3,2,c,z3)==0
    assert level(3,1,c,z3) == t**2*n*(2*t-1)*(18*h*t-5*h+9*t-3)/(9*(4*t-1))
    print("c =", c)
    print("z3 =", z3)
    pairs = []
    for i,k in [(4,3),(5,4),(5,3)]:
        value = level(i,k,c,z3)
        slope = level(i,k,c,z3,K.one)-value
        assert level(i,k,c,z3,2*K.one) == value+2*slope
        pairs.append((slope, value))
    return pairs


def eliminate(pairs):
    H,T = sp.symbols("h t")
    out = []
    a,u = pairs[0]
    for index in (1,2):
        c,v = pairs[index]
        det = a*v-c*u
        # Do not divide by the leading entry of any row.
        multiplier = 3240*(4*h-1)*(2*t-1)**4
        if index==1:
            multiplier = multiplier*t**2/(4*t-1)
        clean = det*multiplier
        assert clean.denom == K.ring.one
        poly = sp.Poly(clean.numer.as_expr(),T,H,domain=sp.ZZ)
        assert poly.degree(T)==7 and poly.degree(H)==5
        out.append(poly.as_expr())
        grid = [[int(poly.nth(i,j)) for j in range(6)] for i in range(8)]
        print("M"+str(index)+" [t^0..7][h^0..5] =",grid)
    R = sp.Poly(sp.resultant(*out,T),H,domain=sp.ZZ)
    assert R.degree()==66
    shifted = R.shift(5)
    coeffs = shifted.all_coeffs()
    assert len(coeffs)==67 and min(coeffs)>0
    print("Res degree",R.degree(),"all 67 coefficients after h -> h+5 positive")
    print("Res(5), Res(75):",R.eval(5),R.eval(75))
    assert R.eval(2)==0
    print("Res(2)=0, use quadratic68.py for that integer")


if __name__ == "__main__":
    eliminate(rows())
