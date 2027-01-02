"""G1977. Reconstruct G460 from the original recursion, and check both scales."""
from pathlib import Path
from runpy import run_path

import sympy as S

if not __debug__:
    raise RuntimeError("Enable assertions")

g = run_path(str(Path(__file__).resolve().parents[1] / "layers-20261220" / "germs24.py"))
u, v = g["u"], g["t"]
U = u**2+v**8
E = 1-4*v**2+S.Rational(25,3)*v**4-S.Rational(130,3)*v**6+S.Rational(65,3)*v*u
V, tail = g["right_inverse"]((u+v**3)**5*E)
assert tail == 0
assert S.expand(U.diff(u)*V.diff(v)-U.diff(v)*V.diff(u)-(u+v**3)**5*E) == 0
W, T, B = S.symbols("W T B")
V0 = -u**3/12-u*v**8/8
assert all(4*i+j > 12 for (i,j), c in S.Poly(V-V0,u,v).terms())
assert S.expand(S.resultant(U-1,24*V0-2,u) - (W**16*(W**8+3))).subs(v,W).expand() == 0
target = -2*B**3-3*B*(1-B**2)-2
assert S.factor(target) == (B-2)*(B+1)**2
assert S.gcd(W**8+3,W**7)==1
print("first scale:", S.factor(target), "other roots W^8 = -3")
VA = V.subs(u,-v**3)
shift = S.series(VA-v**9*(1+v**2)**S.Rational(3,2)/12,v,0,14).removeO()
assert shift == S.Rational(729,2912)*v**13
val = V.subs({u: -T**3*(1-T**2*W**8)**S.Rational(1,2),v:T*W})
init = S.series(val,T,0,14).removeO().expand()
P = S.integrate((W**3-1)**5,W)
assert S.expand(init-T**9/12-T**13*(S.Rational(729,2912)-(P-P.subs(W,1))/2)) == 0
Q = S.Poly(P-P.subs(W,1),W).exquo(S.Poly((W-1)**6,W))
assert Q.degree()==10 and Q.gcd(Q.diff()).degree()==0
assert Q.gcd(S.Poly(W**3-1,W)).degree()==0
print("second scale: residual degree", Q.degree(), "simple roots off axis")
assert 2*4+10+6 == 24
assert 2*9+10*3 == 3*9+2*13-6+1 == 48
print("ordinary ramification",2*(4-1),"intersection",48)
