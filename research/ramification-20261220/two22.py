"""G408-G411. Proved polynomial cutoffs and exact searches for c=2.
All rational inequalities here are necessary only. Use with polygon22.py.
"""
from fractions import Fraction as Q
from sympy import Poly, symbols, expand


def F(m, k):
    a = Q(k, 2*k-1)
    return a*(m-2)**2 + 2*a**2*m**2


def shifts():
    K, x = symbols("K x")

    def check(tag, lo, f):
        a = Poly(expand(f.subs(K, x+lo)), x).all_coeffs()
        assert all(v > 0 for v in a), (tag, a)
        print(tag, "K >=", lo, a)

    check("multi k>=2 q>=3", 4, 5*K*K+K-F(K+4, 2))
    check("multi k>=2 q=2 p>=5", 4, 3*K*K+K-F(3*(K+Q(9,2))/4, 2))
    check("multi k>=5 p=3 q=2", 4, K*(K+1)-F(96*(K+Q(21,5))/161, 5))
    check("multi k>=2 p=3 q=2", 12, K*(K+1)-F(24*(K+Q(9,2))/37, 2))
    check("multi k=1 A>=10", 4, 10*K*K+K-3*(K+3)**2-(K+3))
    t = 3*K/4+Q(5,2)
    check("multi k=1 A>=3", 11, 3*K*K+K-3*t**2-t)
    t = (24*K+70)/37
    check("multi k=1 R=2", 38, K*K+2*(K-2)+2-2*t*(t+2))
    t = (96*K+266)/155
    check("multi k=1 R>=3", 62, K*K+2-2*t**2-K*(2*t-K+2)/2)
    t = K+1
    check("single A>=3", 4, 2*(3*K*K+2*K-1)-3*t*t-5*t)
    t = Q(48,67)*(K+4)-2
    check("single p=3 q=2", 15, 2*(K*K+2*K-1)-3*t*t-5*t)


def multi():
    from math import gcd
    for K in range(4, 62):
        for k in range(1, 5):
            if k >= 2 and K >= 12:
                continue
            for q in (2, 3):
                for p in range(q+1, 12):
                    A = p*q-p-q
                    if gcd(p,q)>1 or A>9 or (A>1 and (k>=2 or K>=11)):
                        continue
                    for nu in range(2, K//2+1):
                        if K % nu:
                            continue
                        for R in range(1, nu+1):
                            n = k*R
                            if nu % R or n<2 or (k==1 and R==2 and K>=38):
                                continue
                            B, m = n*K, (nu//R)*(n+1)
                            Delta = K//R*(n+1)
                            exc = k==1 and R==nu
                            delta2 = A*K*K+nu*(K-nu-1)+2
                            for T in range(1, k*K+1+int(exc)):
                                M, t = 4*k+T, 2*k+T
                                if M < m:
                                    continue
                                lo = max(T, R*T-(2*R if exc else R-1))
                                if ((p+q)*B-1)*M >= p*q*Delta*(B-lo):
                                    continue
                                D = (M-1)*(M-2)
                                u = Q(2*k-2,2*k-1)
                                X = 2+2*(1+u)
                                beta = Q(D,(2*k-1)**2)
                                upper = Q(t*(t-1),k*(2*k-1))+beta*(2-4*u/(2*k*X))
                                if upper < delta2:
                                    continue
                                loss = Q(nu*(nu+1)*(M-m)*(M-m-1),m*(m-1))
                                if k==1:
                                    loss = Q((nu+1)*(M-1)*(M-2-2*R),R+1) + nu*(nu+1)
                                if upper-loss < delta2:
                                    continue
                                yield p,q,K,k,R,nu,T,M


def single():
    for B in range(4, 15):
        for T in range(1, B):
            M, t = T+4, T+2
            if (5*B-1)*M >= 12*B*(B-T):
                continue
            for ell in range(2, B):
                if 2*(B*B+ell*(B-1)+1) <= (1-ell)*t*(t-1)+4*(M-1)*t:
                    yield B,T,ell,M


def original_charts(rows):
    # The minimum weight d is realized by an actual zero fibre chart.
    for p,q,K,k,R,nu,T,M in rows:
        n = k*R
        B = n*K
        D = (n+1)*K//R
        for ell in range(n*nu, B, n*nu):
            exc = R>=2 and n==R==nu and ell==R*R
            min_a = R-int(exc)
            for S in range(T,B):
                if ((p+q)*B-1)*M >= p*q*D*(B-S):
                    break
                for d in range(1,S//T+1):
                    if 1<d<min_a:
                        continue
                    if S < (T-1)*max(min_a,d)+d:
                        continue
                    if S < R*T-(2*R if exc else R-1):
                        continue
                    if not exc and d>1 and S < R*T:
                        continue
                    slope = 1+Q(d*D*ell,B*(ell-1))
                    if B*(slope-1)<slope*ell:
                        continue
                    if ((p+q)*(B-1)-1)*(B-1)*M >= p*q*D*(B-2)*(B-S):
                        continue
                    yield B, B+d*D, ell, B-S, d*M, d, T, K, R


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    shifts()
    s = list(single())
    print("single B T ell M", s)
    m = list(multi())
    print("multi p q K k R nu T M", len(m))
    for row in m:
        print(*row)
    a = list(original_charts(m))
    print("chart tuples", len(a), "different B,A,ell", len(set(r[:3] for r in a)))
    print("remaining K R T", sorted(set((r[-2],r[-1],r[-3]) for r in a)))
