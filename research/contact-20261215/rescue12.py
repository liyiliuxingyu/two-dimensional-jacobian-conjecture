"""G167d-e. Exact identities before truncation and residue class checks."""
from sympy import symbols, expand, Poly

B, Z, C, H, c, h, d, w = symbols("B Z C H c h d w")
Q = 1+B
S = C+H
dQ = 3*B+Z
dS = c+h
F = (-3*S*S+S*(2*dS-2*Q*dQ+d*w+6*Q**2-3*Q)
     -Q**2*dS+Q**3*dQ-2*d*w*Q**2-3*Q**4+3*Q**3)
L0 = 3*C-c-B*h
L1 = 3*H-h-B*c
F2 = Q*(L0+L1)+Q**3*Z-2*d*w*Q**2-3*S*S+d*w*S
assert expand(F-F2-2*S*(dS-Q*Z))==0
odd = expand((F2-F2.subs({w:-w,B:-B,H:-H,Z:-Z,h:-h}))/2)
test = (2*B*L0+(1+B**2)*L1+(1+6*B**2+B**4)*Z-2*d*w*(1+3*B**2)
        -6*C*H-3*B*(C*C+H*H)+d*w*(C+B*H))
assert expand(odd + B*(F2-odd) - test)==0
print("G167d projected polynomial and exact error checked")
h1,h3,z = symbols("h1 h3 z")
hh = h1+h3
cc = B*hh
actual = ((1+B**2)*(h1+B**2*h3)+(1+B**4)*z-d*w*(1+3*B**2)
          -3*B*(cc**2+hh**2)+d*w*(cc+B*hh))
expected = (1+B**2)*(h1+B**2*h3+(1+B**2)*z+d*w+B*hh**2)
assert Poly(actual-expected,B,h1,h3,w,d,z,modulus=2).is_zero
for i in (1,3,5,7):
    assert ((3-i)//2)%2==(i%4==1)
    if i%4==3:
        assert ((i-3)//4)%2==(i!=3)
        assert ((i+3)//2)%2==1
    else:
        assert ((i+3)//2)%2==0
print("G167e reduction and congruences checked")
