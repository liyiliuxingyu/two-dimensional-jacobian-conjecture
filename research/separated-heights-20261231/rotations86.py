"""G5501--5503, exact first differences in finite test lists."""
from itertools import combinations
from math import gcd
from sympy import symbols, diff, cancel, Rational

z, b = symbols("z b")
total = surviving = 0
for R in range(2, 20):
    for E in range(2, 17):
        # Enumerate every support with 1..3 nonzero coefficients.
        for size in range(1, 4):
            for supp in combinations(range(1,E),size):
                a = supp[0]
                G = gcd(R,*supp)
                if a >= R or gcd(E,G)>1:
                    continue
                contact = [next((j for j in supp if (k*j)%R), E)
                           for k in range(R)]
                assert contact.count(E)==G
                total += 1
                ok = sum(contact)+a*(E-a)==R*E
                assert ok == (G==R-a)
                if ok:
                    surviving += 1
                    assert all(c in (a,E) for c in contact)
                    n,t = R//G,E-a
                    assert n>=2 and E==(n-1)*G+t and gcd(t,G)==1
                    assert n*E-(n-1)*(E+G)==t
print("R=2..19 E=2..16 support sizes 1..3 eligible and equality:",total,surviving)
cases = 0
for n in range(2,10):
    for G in range(1,7):
        for t in range(1,7):
            if gcd(t,G)!=1:
                continue
            j=n-1
            E=j*G+t
            F=Rational(t,n*E)*(z**n-b)/z**j
            # H'/H divided by D, W/D = t.
            logarithmic=t/z+n*G*z**j/(z**n-b)
            assert cancel(diff(F,z)+Rational(j,t)*logarithmic*F-1)==0
            cases+=1
print("G5503 rational differential identities (n=2..9, coprime G,t=1..6):",cases)
print("No realization by a polynomial pair is assumed or inferred.")
