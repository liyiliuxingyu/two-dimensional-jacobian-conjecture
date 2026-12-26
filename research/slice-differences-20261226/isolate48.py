"""Exact inequalities G2000-2001. The final sample is only a diagnostic."""
from fractions import Fraction as Q
from math import factorial, gcd, lcm, prod, isqrt


def W(d):
    return 2**(d//2-2)*3**(d//3-2)


def score(d, b, delta, C):
    x = max(b, d-1-b)
    B = lcm(*range(1,d))//lcm(*range(1,x+1))
    r = prod((i+delta)/(d-i-delta) for i in range(d) if i != b)
    return Q(W(d)*d**(d-1)*r, factorial(d-1)*B*C)


def prime(a):
    return a > 1 and all(a % t for t in range(2,isqrt(a)+1))


def integer_check(d, b, delta, C, bound):
    a, t = delta.as_integer_ratio()
    num, den = W(d), C
    # Each prime power lost by deleting position b supplies one prime.
    for p in range(2,d):
        if prime(p):
            j = p
            while j < d:
                if j > b and j > d-1-b:
                    den *= p
                j *= p
    for i in range(d):
        if i:
            den *= i
        if i != b:
            num *= d*(i*t+a)
            den *= (d-i)*t-a
    assert num > bound*den
    return Q(num, den)


def bounds():
    tests = 0
    cases = [(11,18,6),(13,65,17),(17,11000,2000)]
    rows = [(d,c,delta,low,range(d)) for d,x,y in cases
            for c,delta,low in ((1,Q(1,2*d),x),(d-1,Q(1,d-2),y))]
    rows.append((7,1,Q(2,19),1,range(7)))
    for t,b in ((11,5),(13,1)):
        assert (1+t*b) % 7 == 0
        rows.append((7,1,Q(1,t),2 if t == 11 else 29,[b]))
    for d,c,delta,low,indices in rows:
        scores = []
        for b in indices:
            ratio = score(d,b,delta,c)
            assert ratio == integer_check(d,b,delta,c,low) and ratio > low
            scores.append((ratio,b))
            tests += 1
        val, idx = min(scores)
        if d == 7 and delta == Q(2,19):
            assert idx == 3
        print(f"d={d} C={c} delta={delta} min at {idx}: {val} > {low}")
    initial = Q(19**18*W(19), 2**19*19**4*factorial(18))
    assert initial > 2 and tests == 91
    print(f"R(19)={initial}; exact comparisons={tests}")


def sample():
    # Scan the denominators themselves. A prime dividing all cleared
    # coefficients except one must be coprime to the remaining one.
    small = [p for p in range(7,48) if prime(p)]
    count = 0
    for p in small:
        for q in small:
            if p >= q:
                continue
            h = p*q
            for P in [x for x in range(h+1,h+200) if prime(x)][:10]:
                for d,t in ((p,q),(q,p)):
                    a,n = max(((-n*pow(P,-1,t))%t,n)
                              for n in range(d,q+1,d))
                    assert a >= q//d
                    den = [u*(n+P*(h-u)) for u in range(1,h)
                           if u % d and (n+P*(h-u))%t == 0]
                    assert len(den) == d-1
                    M = lcm(*den)
                    coeff = [M//v for v in den]
                    assert gcd(*coeff) == 1
                    assert any(gcd(*(coeff[:i]+coeff[i+1:])) > 1
                               for i in range(len(den)))
                    count += 1
    print(f"diagnostic rows={count}")


if __name__ == "__main__":
    bounds()
    sample()
