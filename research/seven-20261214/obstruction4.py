"""Exact finite checks for A11. No converse from admissible parameters."""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Assertions are required")


def val(n, p):
    assert n != 0
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def check(p, start, step):
    H = next(i for i in range(1, p) if pow(2, i, p) == 1)
    b = next(i for i in range(H) if (3*2**i-1) % p == 0)
    R, T = 2**H, 3*2**b
    u, w = val(R-1, p), val(R-T, p)
    assert 1 <= b <= H-3 and w >= u
    l0 = ((R-T)//p**w * pow((R-1)//p**u, -1, p)) % p
    assert start == 1+b+H*p**(w-u)*l0
    assert step == H*p**(w-u+1)
    for d in range(start, start+3*step, step):
        Q = 3*2**(d-1)
        assert Q % p == 1
        den = sum(val(Q-2**j, p) for j in range(2, H+1))
        num = sum(val(Q-3*2**(j-2), p) for j in range(2, H))
        assert den > num == w
    print("p,H,b,u,w,start,step:", p, H, b, u, w, start, step)


def five():
    for n in range(1, 89):
        a, q = 46*n-1, 16
        Y = F(a+n)
        x = [F(n)]
        for k in range(2, 5):
            increment = F(2**(2*k-3), 3*q-2**k)*Y
            x.append(increment)
            Y += increment/2**(k-1)
        feasible = all(v.denominator == 1 for v in x[:-1]) and (2*x[-1]).denominator == 1
        assert feasible == (n == 15)
        if feasible:
            assert a == 689 and x == [15, 32, 144, 756]
            print("D+1=5, a=689, increments:", *x)


if __name__ == "__main__":
    five()
    for row in [(5, 18, 20), (11, 33, 110), (13, 45, 156),
                (23, 103, 253), (71, 69600, 176435)]:
        check(*row)
