"""Arithmetic verification of the small-order reduction, not of CFSG."""
from math import gcd, factorial

bound = 8160
prime_powers = [5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25]
def psl2(q):
    return q*(q*q-1)//gcd(q-1, 2)

orders = {f"L2({q})": psl2(q) for q in prime_powers}
orders.update(A7=factorial(7)//2, L33=27*26*8, U33=27*28*8,
              M11=11*10*9*8)
assert sorted(orders.values()) == [
    60,168,360,504,660,1092,2448,2520,3420,4080,5616,6048,6072,7800,7920]
assert [(s,t) for s,n in orders.items() for t in range(2,4) if n**t<bound]==[("L2(5)",2)]
assert 2*psl2(16)==bound and 2*psl2(25)>bound
assert all(2*orders[s]>=bound for s in ("L33","U33","M11"))
assert all(orders[s]%5 for s in ("L33","U33"))
assert 360<2*60**2<bound
# For a primitive fifth root z, t=z+1/z satisfies t^2+t-1=0.
# Integer roots of this monic polynomial could only be +1 or -1.
assert all(t*t+t-1 for t in [-1,1])
print("15 simple orders; only A5 squared fits; first field-extension boundary 8160.")
