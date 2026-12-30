"""Top six levels with two independent integer parameters (w,h), t denotes u."""
from functools import cache
from math import comb
import sympy as sp
from sympy.polys.fields import field

K, h, t, w = field("h,t,w", sp.QQ)
b = t**2/(4*t-1)
n = 2*w+h+1
alpha, beta = (3*w+h)/3, (3*w+h-1)/3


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


def eliminate():
    assert coefficient(0,0,2) == 1
    assert all(level(1,k)==0 for k in [0,1])
    c = -level(2,2)
    assert c == (12*w*t+6*h*t-3*w-2*h+12*t-2)/6
    assert all(level(2,k,c)==0 for k in [0,1,2])
    z3 = -level(3,2,c)
    assert level(3,2,c,z3)==0
    assert level(3,1,c,z3) == t**2*n*(2*t-1)*(12*w*t-3*w+6*h*t-2*h+9*t-3)/(9*(4*t-1))
    pairs = []
    for i,k in [(4,3),(5,4),(5,3)]:
        value = level(i,k,c,z3)
        slope = level(i,k,c,z3,K.one)-value
        pairs.append((slope,value))
    d = 3240*(3*w+h-1)*(2*t-1)**4
    p,q = pairs[0]
    matrices = []
    for (r,s),mult in zip(pairs[1:],(d*t**2/(4*t-1),d)):
        z = mult*(p*s-r*q)
        assert z.denom == K.ring.one
        data = z.numer.to_dict()
        assert max(i for (j,i,k) in data) == 7
        assert max(j+k for (j,i,k) in data) == 5
        assert all(x == int(x) for x in data.values())
        matrices.append([{(j,k):int(x) for (j,r,k),x in data.items() if r==i}
                         for i in range(8)])
    return matrices


def det(matrices,x,y,drop):
    # h=x, w=y. The index 'drop' removes a known factor t when x=2.
    from bareiss68 import determinant
    ncols = 7-drop
    M = []
    for coeff in matrices:
        v = [sum(c*x**i*y**j for (i,j),c in poly.items()) for poly in coeff]
        if drop:
            assert x==2 and v[0]==0
        row = v[drop:][::-1]
        for i in range(ncols):
            M.append([0]*i+row+[0]*(ncols-1-i))
    return determinant(M)


def certificate(matrices):
    from bareiss68 import first_differences
    # total degree <= 14*5=70. Evaluate the integer Newton coefficients.
    d = 70
    A = [list(first_differences([det(matrices,i+5,i+5+j,0) for j in range(d+1-i)]))
         for i in range(d+1)]
    pairs = {(i,j):x for j in range(d+1)
             for i,x in enumerate(first_differences([v[j] for v in A[:d+1-j]]))}
    assert len(pairs) == 2556
    assert all(c>=0 for c in pairs.values()) and pairs[0,0]>0
    print("Mixed differences",len(pairs),"nonnegative, positive",sum(c>0 for c in pairs.values()))
    print("Max total degree",max(i+j for (i,j),c in pairs.items() if c))
    print("R(5,5)",pairs[0,0])
    # h=2. Remove t symbolically, then apply a univariate argument.
    for m in matrices:
        assert all(sum(c*2**i for (i,k),c in m[0].items() if k==j)==0 for j in range(6))
    single = list(first_differences([-det(matrices,2,i+2,1) for i in range(61)]))
    assert len(single)==61 and min(single)>=0 and single[0]>0
    print("h=2 reduced negative determinant, sign reversed",sum(c>0 for c in single),
          "positive differences among",len(single))
    print("Value at w=2",single[0])


if __name__ == "__main__":
    certificate(eliminate())
