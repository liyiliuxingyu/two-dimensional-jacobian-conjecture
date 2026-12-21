"""Exact arithmetic for G401-G402. Bounds precede the finite search."""
from sympy import Poly, Rational as Q, expand, symbols

if not __debug__:
    raise RuntimeError("Enable assertions")


def positive(label, f, lo):
    z = symbols("z")
    coeffs = Poly(expand(f.subs(K, z + lo)), z).all_coeffs()
    assert all(a > 0 for a in coeffs), (label, coeffs)
    print(label, "K >=", lo, coeffs)


def F(x):
    return 2*(x-2)**2/3 + 4*x*x/9


K = symbols("K")
positive("many other", 3*K*K-F(K+Q(7,2)), 4)
positive("many 3,2", K*(K+1)-F(Q(24,37)*(K+Q(7,2))), 4)
positive("one q>=3", 5*K*K-2*(K+2)**2, 4)
positive("one q=2, p>=5", 3*K*K-2*(3*(K+5)/4-2)**2, 4)
positive("one 3,2", 37**2*K*(K+1)-2*(24*K+46)**2, 16)
positive("ordinary", 37**2*K*(K+1)-2*(24*K+22)**2, 5)
positive("exceptional R>=3", 155**2*K*(K+1)-2*(96*K+170)**2, 9)

survivors = []
examined = 0
for K in range(4, 16):
    for R in range(2, K//2+1):
        for nu in range(R, K//2 + 1, R):
            if K % nu:
                continue
            for exc in [False, True]:
                if exc and nu != R:
                    continue
                for T in range(1, K+2):
                    t, B, D = T+1, R*K, (R+1)*(K//R)
                    lo = max(T, R*T - (2*R if exc else R-1))
                    for S in range(lo, B):
                        examined += 1
                        if K*K+nu*(K-nu-1)+2 > 2*t*t:
                            continue
                        if (5*B-1)*(t+2) > 6*D*(B-S):
                            continue
                        survivors.append((K, R, nu, exc, T, S, t+2))

print("tuples", examined, "survive", survivors)
assert survivors == [(6, 2, 2, True, 4, 4, 7)]
B, D, T, M = 12, 9, 4, 7
S_c = 2*(T-1)
left = (5*(B-1)-1)*M
right = 6*((B-2)*(D+T-S_c)-(B-T))
assert (left, right) == (378, 372)
print("G250e requires", left, "<=", right)
assert left > right
