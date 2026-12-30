"""Fourth coefficient, parity reduction, and tridiagonal recurrence."""
from math import comb
from fractions import Fraction as Q
from sympy import symbols, cancel, Rational

a, n, b = symbols("alpha n b")


def fourth():
    # The input rows are A and -B_2/c, with the same two terminal coefficients.
    def theta_over_F(p):
        u = n*b
        v = -2*b*(2*p-n+1)
        x = (2*b*v-u)/(4*b-1)
        y = (2*u-v)/(4*b-1)
        z = ((n-1)*x-(p-n+1)*y)/(b*(2*p-n+1))
        return y,z

    s,t = theta_over_F(a-1)
    f,g = theta_over_F(a-Rational(2,3))
    assert cancel(s/2-f+b*(6*a+1)/(3*(4*b-1)))==0
    assert cancel(t/2-g-(6*a+12*b*n-12*b-3*n+4)/(6*(4*b-1)))==0
    print("Fourth level: coefficients at n-2 and n-3 verified over Q(alpha,n,b)")


def choose(r,m):
    v = Q(1)
    for i in range(m):
        v *= (r-i)/(i+1)
    return v


def hypo(k,d,c):
    v = [Q(1)]
    for i in range(k):
        v.append(v[-1]*(i-k)*(i+d)/((i+1)*(i+c)))
    return v


def test(k,eps,h):
    n = 2*k+eps
    r = Q(n-1,2)-Q(h,6)
    c = Q(1,2)+eps
    d = Q(1+eps,2)+Q(h,6)
    A = hypo(k,d,c)
    l = choose(r,k+eps)*comb(k+eps,k)
    for i in range(k+1):
        raw = choose(r,k+eps+i)*comb(k+eps+i,k-i)
        assert raw == l*A[i]/4**i
    prev = (hypo(k-1,d,c) if k else [])+[Q(0),Q(0)]
    next_row = hypo(k+1,d,c)
    A.append(Q(0))
    for i in range(k+2):
        x = A[i-1] if i else 0
        y = prev[i-1] if i else 0
        assert ((k+c)*next_row[i]+k*(prev[i]-y)
                == (2*k+c)*A[i]-(k+d)*x)


def main():
    fourth()
    count = 0
    for h in (1,2,4,5,7,8,13,20,34):
        for eps in (0,1):
            for k in range(26):
                test(k,eps,h)
                count += 1
    print("Exact parity conversion and contiguous identities:",count,"small cases")
    # Independent finite check of the strict bound in the short interval.
    count = 0
    for A in range(2,31):
        for h in range(1,31):
            if h==1 and A>2:
                continue
            M,eps = divmod((2*A+1)*h+1,2)
            for r in range(2,A+1):
                L = M-r+1
                c = Q(1,2)+eps
                D = Q(1,2)+Q(h,3)
                assert 2*L+c>D and 4*(L-1+(1+c)/2)*(2*L+c)>r*r*D*D
                count += 1
    print("Short interval bound:",count,"finite checks")


if __name__ == "__main__":
    main()
