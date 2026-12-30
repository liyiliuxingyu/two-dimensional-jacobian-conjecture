"""Rebuild the two matrix polynomials without using six68.py or quadratic68.py."""
from pathlib import Path
import sys
from sympy import QQ
from sympy.polys.fields import field

K, h, u = field("h,u", QQ)
n, alpha = 3*h+1, 4*h/3
b = u**2/(4*u-1)
one, zero = K.one, K.zero
F, G = [one, one, b], [one, u]


def scale(a, P):
    return [a*x for x in P]


def add(P, Q):
    return [x+y for x,y in zip(P+[zero]*len(Q),Q+[zero]*len(P))][:max(len(P),len(Q))]


def mult(P, Q):
    v = [zero]*(len(P)+len(Q)-1)
    for i,x in enumerate(P):
        for j,y in enumerate(Q):
            v[i+j] += x*y
    return v


def dot(P, Y, j=0):
    assert len(P)+j <= len(Y)
    return sum(x*Y[i+j] for i,x in enumerate(P))


def moments(theta, v, w):
    # r_j = [t^(n-j)] const*F^(theta-4), 0 <= j <= 10.
    # Compute both basis solutions BEFORE specifying the two initial data.
    def solve(x,y):
        A = [x,y]
        for j in range(9):
            a = j-n
            c = theta-3
            A.append(-(a*A[-2]+(a+c)*A[-1])/(b*(a+2*c)))
        return A

    X,Y = solve(one,zero),solve(zero,one)
    F2 = mult(F,F)
    P = mult(F2,F2)
    a,b1,c,d = dot(P,X),dot(P,Y),dot(P,X,1),dot(P,Y,1)
    det = a*d-b1*c
    assert det != 0
    # This is a formal identity in the parameter field. At an admissible
    # specialization, invertibility also follows from the stepwise lowering.
    A = add(scale((d*v-b1*w)/det,X),scale((a*w-c*v)/det,Y))
    assert dot(P,A) == v and dot(P,A,1) == w
    return A


def derivative(theta,c):
    # T_i=F^i [z^i](1+G/F*z+c/F*z^2)^theta, from the z-derivative.
    seq = [[one],scale(theta,G)]
    for i in range(2,6):
        seq.append(add(scale((theta-i+1)/i,mult(G,seq[-1])),
                       scale((2*theta-i+2)*c/i,mult(F,seq[-2]))))
    return seq


A = moments(alpha-1,b,-2*b)
B = moments(alpha-K(1)/3,b*(2*u-1),2*b-u)


def read(i,k,c,x,y):
    total = zero
    for j,z,r,dist in [(0,1/alpha,A,-1),(1,one,B,0),(3,x,A,0),(4,y,B,1)]:
        if j<=i and z:
            p = derivative(alpha-K(j)/3,c)[i-j]
            times = 4-dist-i+j
            assert times >= 0
            for _ in range(times):
                p = mult(p,F)
            total += z*dot(p,r,k)
    return total


def main():
    # Only import constant matrices. Never call its evaluator or determinant.
    here = Path(__file__).resolve().parent if __file__ != '<stdin>' else Path('research/punctured-chart-20261230')
    sys.path.insert(0,str(here))
    from bareiss68 import M1,M2
    c = -read(2,2,zero,zero,zero)
    x = -read(3,2,c,zero,zero)
    assert read(3,2,c,x,zero)==0
    assert read(3,1,c,x,zero)==u**2*n*(2*u-1)*(18*h*u-5*h+9*u-3)/(9*(4*u-1))
    vals = [(read(i,k,c,x,one),read(i,k,c,x,zero)) for i,k in ((4,3),(5,4),(5,3))]
    P,Q = vals[0]
    D = 3240*(4*h-1)*(2*u-1)**4
    for table,(r,s),const in zip((M1,M2),vals[1:],(D*u**2/(4*u-1),D)):
        got = const*(P*s-Q*r)
        target = sum(u**i*sum(h**j*v for j,v in enumerate(row))
                     for i,row in enumerate(table))
        assert got == target
    print("Moment recurrence at shifted exponent, z differentiation, row comparison OK")
    print("Both symbolic matrices (96 entries) agree over Q(h,u)")


if __name__ == "__main__":
    main()
