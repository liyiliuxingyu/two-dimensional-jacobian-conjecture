"""Second descent at a nonintegral exponent, then the h=2 exception."""
from sympy import binomial, expand, cancel, Rational, symbols, resultant

h, d, e, b = symbols("h d e b")
n = 3*h+1
alpha, beta = 4*h/3, (4*h-1)/3


def lower(p, terms):
    """Return p times the coefficients of a multiple of F^(p-1)."""
    s1, s2 = n*terms[n], (2*p-n+1)*terms[n-1]
    values = {n-1: (2*b*s2-s1)/(4*b-1), n-2: (2*s1-s2)/(4*b-1)}
    values[n] = p*terms[n]-values[n-1]-b*values[n-2]
    for j in (n-1, n-2):
        values[j-2] = cancel((j*values[j]-(p-j)*values[j-1])/(b*(2*p-j)))
    return values


def second():
    A = {n-2: 1, n-1: -2*b, n: b}
    B = {n-1: 2*b*d-e, n: -b*d+2*b*e}
    Y, Z = lower(alpha-1, A), lower(beta, B)
    W = {i: (d**2*Y[i]+2*d*e*Y[i-1]+e**2*Y[i-2])/2+d*Z[i]+e*Z[i-1]
         for i in [n-2,n-1,n]}
    P = b*d**2-4*b*d*e+e**2
    assert cancel(W[n-1]+2*b*W[n-2]+n*P/2) == 0
    assert cancel(W[n]-b*W[n-2]-(5*h+2)*P/6) == 0
    assert expand(d*B[n]+e*B[n-1]+P) == 0
    print("second level: residuals = -(3h+1)P/2 and (5h+2)P/6")
    print("P =", P, "; d*B[n]+e*B[n-1]=-P")


def exceptional():
    def coef(p,j):
        return sum(binomial(p,j-i)*binomial(j-i,i)*b**i for i in range(j//2+1))

    C = coef(Rational(8,3),7)
    D, E = [coef(Rational(7,3),j) for j in (7,6)]
    f = -19683*C/8
    g = -387420489*(D**2+4*b*D*E+b*E**2)
    p = 405*b**3-270*b**2+63*b-5
    q = (19289340*b**7-38578680*b**6+31720248*b**5-14220360*b**4+
         3779055*b**3-597240*b**2+52080*b-1936)
    assert expand(f-p) == expand(g-q) == 0
    R = resultant(p,q,b)
    assert R == 325788210711162476325
    print("h=2: scaled polynomials =", p, ";", q)
    print("nonzero resultant =",R)


if __name__ == "__main__":
    second()
    exceptional()
