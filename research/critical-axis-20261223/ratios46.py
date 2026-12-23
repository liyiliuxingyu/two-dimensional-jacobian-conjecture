"""Check the cubic-root moment identities as rational functions (G1766)."""
import sympy as s
from math import comb

c=s.symbols("c")
form=[
    1,3,3*(c+2)*(3*c-1)/(c*(c+1)),
    3*(9*c**3+45*c**2+24*c-20)/(c*(c+1)*(c+2)),
    27*(3*c**3+21*c**2+6*c-8)/(c*(c+1)*(c+2)),
    27*(c+5)*(3*c+2)*(3*c**3+33*c**2+48*c-32)/s.rf(c,5)]
for i in range(1,6):
    a=[0,0,0]
    for j in range(2*i+2):
        k=i-j
        if k<0:
            k=-1-k
        ratio=(-1)**abs(i-j)*s.prod((c-l-2)/(c+l) for l in range(k))
        a[(j-i)%3]+=comb(2*i+1,j)*ratio
    assert s.cancel(a[0]+a[1])==s.cancel(a[2])==s.cancel(a[0]-form[i])==0
    print(i,s.factor(a[0]))
assert s.cancel(form[3]/(7*form[2]*form[1])
                -(9*c**3+45*c**2+24*c-20)/(21*(c+2)**2*(3*c-1)))==0
print("Five exact rational identities and the normalized ratio passed.")
