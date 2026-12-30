"""Seventh level with R5 free and the binomial value of R6."""
from six68 import K, h, n, t, b, coefficient, level
from bareiss68 import determinant, first_differences


def two_polys():
    c = -level(2,2)
    z3 = -level(3,2,c)
    g = -3*level(3,1,c,z3)/(b*(1-4*b))
    q = b*(1-4*b)*h*(h-1)*g**2/(2*(n-3))
    z4 = K.zero
    def Z(i,k):
        return level(i,k,c,z3,z4)
    # Values as affine forms in z4 and z6. Reuse the first four rows.
    v = [Z(4,3),Z(5,4),Z(6,4),Z(6,3)+2*Z(5,3)/3-q]
    z4 = K.one
    r = [x-y for x,y in zip([Z(4,3),Z(5,4),Z(6,4),Z(6,3)+2*Z(5,3)/3-q],v)]
    s = [K.zero,K.zero,coefficient(0,1,4),coefficient(0,1,3)]
    E = v[2]*s[3]-v[3]*s[2]
    B = r[2]*s[3]-r[3]*s[2]
    m = r[0]*v[1]-r[1]*v[0]
    j = r[0]*E-B*v[0]
    D = 3240*t**2*(4*h-1)*(2*t-1)**4/(4*t-1)
    J = D*6*(3*h-2)*(4*h-3)*(2*t-1)**2
    tables = []
    for f,a,d in ((D*m,7,5),(J*j,10,8)):
        assert f.denom == K.ring.one
        data = f.numer.to_dict()
        assert all(int(p)==p for p in data.values())
        assert max(i for e,i in data)==a and max(e for e,i in data)==d
        rows = [[int(data.get((e,i),0)) for e in range(d+1)] for i in range(a+1)]
        tables.append(rows)
    return tables


def det(tables, x):
    M = []
    for rows in tables:
        length = 18-len(rows)
        r = [sum(c*x**j for j,c in enumerate(row)) for row in rows[::-1]]
        for i in range(length):
            M.append([0]*i+r+[0]*(length-i-1))
    assert len(M)==17 and all(len(row)==17 for row in M)
    return determinant(M)


def main():
    from bareiss68 import M1
    T = two_polys()
    assert T[0] == M1
    print("J [u^0..10][h^0..8] =",T[1])
    # Degree bound of the 17 by 17 determinant: 10*5+7*8=106.
    d = list(first_differences([det(T,x+5) for x in range(107)]))
    assert len(d)==107 and min(d[:103])>0 and d[103:]==[0]*4
    print("Difference orders 0..102 positive, 103..106 zero")
    print("Seventh resultant at h=5",d[0])


if __name__ == "__main__":
    main()
