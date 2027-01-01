"""Exact local parity, confluent determinant and bounded-section tests for G7168--7187."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, comb

def grid():
    checked = signs = 0
    for r, t, p, q in product(range(1, 6), range(1, 5), range(1, 9), range(1, 7)):
        if gcd(r,p) != 1 or gcd(t,q) != 1 or p*t <= q*r:
            continue
        a, b = Q(p,r), Q(q,t)
        for L, M, T in product(range(1, 5), repeat=3):
            base = L*p+M*q
            B = r*L+t*M+T
            # Positions 0, the conjugates of w^(p/r), and those of w^(q/t).
            orbs = [(1,T,Q(0)), (r,L,(base-((r-1)*L+t*M+T)*a)/L),
                    (t,M,(base-r*L*a-((t-1)*M+T)*b)/M)]
            assert orbs[1][2]<a and orbs[2][2]<b
            cross = (comb(r,2)*L**2*a+comb(t,2)*M**2*b+
                     r*L*(t*M+T)*a+t*M*T*b)
            assert 2*cross + sum(n*d*d*x for n,d,x in orbs) == B*base
            sig = (r-1)*L+(t-1)*M
            assert (2*cross-sig)%2==0
            signs += sig%2
            H = Q(0)
            for n,d,x in orbs:
                l = (n*x).denominator
                assert d%l==0
                H += (n*l*(1-x)-1)*(d//l)
                assert (n*d*(d-1)*x-d+d//l)%2==0
            assert (B*base+H)%2==0
            for k in (1,2,3):
                local = -k*k*B*base
                for n,d,x in orbs:
                    local += k*n*d*(x-1)+k*d-2*sum((h*n*x)%1 for h in range(1,k*d+1))
                assert local == -k*k*B*base-k*H
                assert local%2==0
            checked += 1
    print("two positive-radius center orbits and an affine line =",checked)
    print("odd block permutation signs =",signs)
    print("local determinant checks =",3*checked)

def exact_rank(rows):
    # Sparse elimination over Q, keyed by original monomials x^i y^j.
    piv = {}
    for row in rows:
        a = {q:Q(z) for q,z in row.items() if z}
        while a:
            j = min(a)
            if j not in piv:
                piv[j] = {q:z/a[j] for q,z in a.items()}
                break
            t = a[j]
            for q,z in piv[j].items():
                a[q] = a.get(q,0)-t*z
                if not a[q]:
                    del a[q]
    return len(piv)

def dimension(d, c, k, strict):
    # Infinity forces i <= d*j/2. At zero set y=x^(-d)+c*x^(-1)+Y.
    columns = [(i,j) for j in range(2*k+1-strict) for i in range(d*j//2+1)]
    rows = {}
    for i,j in columns:
        for a in range(j+1):
            for b in range(j-a+1):
                h = j-a-b
                e = i-d*a-b
                if e < 0:
                    row = rows.setdefault((e,h),{})
                    row[i,j] = row.get((i,j),0) + comb(j,h)*comb(j-h,b)*c**b
    return len(columns)-exact_rank(rows.values())

def examples():
    n = 0
    for d,c in product(range(3,8),(-2,0,1)):
        delta = (d-gcd(d,2))//2
        for k in range(1,6):
            for strict in (0,1):
                actual = dimension(d,c,k,strict)
                assert actual == (1 if c else k+1-strict)
                assert actual-(1-strict+k*(1-delta)) >= 0
                n += 1
        if d == 3:
            print("d, c, delta, dimensions =",d,c,delta,[dimension(d,c,k,0) for k in range(1,6)])
    print("rational matrix dimension checks =",n)

if __name__ == "__main__":
    grid()
    examples()
    print("PASS - formal disk data only, no Keller map constructed")
