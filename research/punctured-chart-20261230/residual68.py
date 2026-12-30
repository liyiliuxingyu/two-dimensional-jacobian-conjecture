"""Second layer for independent n, alpha. Account for the linear X term."""
from sympy import cancel, Rational, symbols

h, d, e, b, n, alpha = symbols("h d e b n alpha")
beta=alpha-Rational(1,3)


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
    assert cancel(W[n]-b*W[n-2]-(3*n-3*alpha-1)*P/6) == 0
    print("Independent n, alpha: both second-layer identities hold")
    a1 = ((n-1-alpha)-2*b*(n-1))/(b*(2*alpha-n+1))
    T = (1-4*b)/(2*alpha-n+1)
    assert cancel(1-2*b+b*a1-alpha*T)==0
    assert cancel(1+2*b*a1-(n-1)*T)==0
    assert cancel(-2*b-b*a1-(alpha-n+1)*T)==0
    w,g = symbols('w g')
    mixed = {n:2*w+h+1, alpha:w+h/3}
    # Correct for both the top coefficient of Y_2 and the Taylor error in degree n.
    L = -n*P/2+g*((n-1)-2*w)*T
    R = (3*n-3*alpha-1)*P/6+g*((alpha-n+1+w)*T-w*(1-4*b)/n)
    newP = P+6*g*(1-4*b)/n
    assert cancel((L+n*newP/2).subs(mixed)) == 0
    assert cancel((R-(3*n-3*alpha-1)*newP/6).subs(mixed)) == 0
    print("Mixed correction: P -> P + 6*g*(1-4*b)/n, no second constraint")


if __name__ == "__main__":
    second()
