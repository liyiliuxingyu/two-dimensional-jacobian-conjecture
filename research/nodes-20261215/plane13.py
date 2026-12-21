"""G182c-e. Regular fans and the two genus expressions, independently of row 39."""
from fractions import Fraction as Q
from math import gcd

from sympy import expand, symbols


def hj(a, b):
    """Negative continued fraction of a/b, with the empty fan at b=0."""
    while b:
        k = (a + b - 1) // b
        assert k >= 2
        yield k
        a, b = b, k*b - a
    assert a == 1


def sub(k, v, u):
    return tuple(k*x - y for x, y in zip(v, u))


def det(u, v):
    return u[0]*v[1] - u[1]*v[0]


def check(q, t, r):
    assert gcd(q, t) == gcd(r, t) == 1
    j = pow(t, -1, q)
    height = (t + r - 1) // r
    fan = [(0, 1), (1, height)]
    neg = [1 + height]
    for k in hj(r, height*r - t):
        fan.append(sub(k, fan[-1], fan[-2]))
        neg.append(k)
    assert fan[-1] == (r, t)
    n = (r-q) // t
    square = Q(1, q*t) - Q(j, q) - Q(fan[-2][1], t)
    assert (square.denominator == 1) == ((r-q) % t == 0)
    if square != -1:
        assert square.denominator != 1
        return None
    neg.append(1)
    fan.append(sub(1, fan[-1], fan[-2]))
    for k in hj(q, j):
        neg.append(k)
        fan.append(sub(k, fan[-1], fan[-2]))
    w = fan.pop()
    y = t // q
    assert w == (-n, -1) and fan[-1] == (1+n*y, y)
    for _ in range(y):
        neg[-1] += 1
        neg.append(1)
        fan.append(sub(1, fan[-1], (-w[0], -w[1])))
    assert fan[-1] == (1, 0)
    assert all(x > 0 and y > 0 for x, y in fan[1:-1])
    assert all(det(a, b) == -1 for a, b in zip(fan, fan[1:]+[w]))

    # Contact vector of the simple-axis case.
    h = 2*t + 1
    d = (2*r, h)
    hits = [0]*len(fan)
    for i, (u, v) in enumerate(zip(fan, fan[1:])):
        a, b = -det(d, v), -det(u, d)
        if min(a, b) >= 0:
            hits[i:i+2] = a, b
            break
    assert sum(hits)
    while len(fan) > 2:
        i = neg.index(1, 1, len(fan)-1)
        assert sub(1, fan[i], fan[i-1]) == fan[i+1]
        for k in (i-1, i+1):
            hits[k] += hits[i]
            neg[k] -= 1
        del fan[i], neg[i], hits[i]
    assert neg == [1, -n]
    assert hits == [h, 2*r]
    if n <= q - 1:
        assert Q(2*r, h) < 2*q
        assert h*(q-1-n)+r+t > q-n
    return n


def formulas():
    q, t, n, b = symbols("q t n b")
    p, r, h = q+1, q+n*t, 2*t+1
    assert expand(p*p - p - n - q*(q-1) - (2*q-n)) == 0
    a, c, m = 3, 2*q, 2*p
    assert expand(q*a-m-(q-2)) == 0
    assert expand(h+m-a-c-h+1) == 0
    assert expand(2*r - m - h*n + n + 2) == 0
    kd = 7-q-b-2*p+3*(q-2)-h*(n+2)
    genus = 1+kd+p*h+r*h
    local = (2*r-1)*t
    expected_b = h*(q-1-n)+r+t
    assert expand(genus - local + b - expected_b) == 0
    assert expand(expected_b - (q-n) - ((h-1)*(q-1-n)+r+t-1)) == 0


def main():
    formulas()
    tested = total = negative = extra = elementary = 0
    for q in range(2, 13):
        for t in range(1, 13):
            if gcd(q, t) != 1:
                continue
            for r in range(1, 1+q*(t+1)):
                if gcd(r, t) != 1:
                    continue
                tested += 1
                n = check(q, t, r)
                if n is not None:
                    total += 1
                    negative += n < 0
                    extra += t > q
                    elementary += t == 1
    assert [r for r in range(1, 20) if r % 3 == 2 and check(2, 3, r) <= 1] == [2, 5]
    assert [r for r in range(1, 27, 2) if check(3, 2, r) <= 2] == [1, 3, 5, 7]
    print("G182c-e symbolic identities OK; 2<=q<=12, 1<=t<=12, 1<=r<=q*(t+1)")
    print("candidates/fans/negative n/extra blowups/t=1", tested, total, negative, extra, elementary)
    print("row 12 after rank bound: r=2,5; row 39: r=1,3,5,7")


if __name__ == "__main__":
    main()
