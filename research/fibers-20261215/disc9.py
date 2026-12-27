"""Certificate for the quartic base discriminant obstruction."""
from itertools import combinations
import sympy as sp

if not __debug__:
    raise RuntimeError("enable assertions")

a,d,t=sp.symbols("a d t")
s=(d*t-a)/(1-t**2)
Q=[0,1]
for i in range(2,7):
    Q.append(sp.cancel(s*Q[-1]-Q[-2]/t))
columns=[sp.Poly(sp.cancel(t**2*(1-t**2)**5*q),t)
         for q in Q[1:]+[-t]]
M=sp.Matrix([[q.nth(k) for q in columns] for k in range(9)])
minors=[M[list(rows),:].det(method="domain-ge")
        for rows in combinations(range(9),7)]
ideal=sp.groebner(minors,a,d,order="grevlex",domain=sp.QQ)
assert ideal.reduce(d**9)[1]==0
assert ideal.reduce(a**5+2*a**3*d**2-3*a*d**4)[1]==0
print("G121n",M.shape,len(minors),"minors")
for p in ideal.polys:
    print(p.as_expr())
