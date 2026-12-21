"""Q205j-k. Two critical precisions for the nonzero reduction of S/2.
All algebra is done in QQ[...]. The valuation comparison is conditional
on the inequalities and substitutions proved in oddreview15.md.
"""
import sympy as s
if not __debug__:
    raise RuntimeError("Assertions required")

n,p,q,T,d,R,w,B,Z,A,I,C,H,U,V=s.symbols("n p q T d R w B Z A I C H U V")
X=1+B+A
small=(A,I,C,H,U,V,Z)
off=dict.fromkeys(small,0)
S0=p*B+q*B**2+d*w*(1+T*B)+R*w*w
S=S0+X*A-2*A*B+2*A*A+2*d*w*A+C+H
SX=w*S.diff(w)+I*S.diff(A)+(n*B+Z)*S.diff(B)+U+V
DX=I+n*B+Z
F=s.expand((2*S-X**2)*(SX-X*DX) - 3*S**2
            + S*(d*w+6*X**2-3*X)-2*d*w*X**2-R*d*w**3-3*X**4+3*X**3-R*w**2*X)
def parity(poly):
    other=poly.xreplace({i:-i for i in (w,B,Z,H,V)})
    return s.expand((poly+other)/2),s.expand((poly-other)/2)
f,M=parity(F)[0],parity(X*F)[1]
N=3*(q-1)**2/(2*q-1)**2
P=3*q/(1+q)
approx={n:N,p:P,T:(2*N-3)*(1-P)/(2-N)}

Q=1+B**2
a21=2*R*((n-1)*p-n+2)+(2*n-1)*T*d*d
M1=Q**2*Z+3*Q*H-(1+3*B**2)*V+6*B*C-B*(B**2+3)*U
f1=3*(C+B*H)
G=s.Poly(F.subs(off),w,B)
assert s.expand(G.coeff_monomial(w**2*B)-a21)==0
a01=G.coeff_monomial(B)
a02=G.coeff_monomial(B**2)
assert s.expand(a01-(n-3)*(1-p))==0
difference=3*q**3*(q-2)/((q+1)**2*(2*q-1))
assert s.cancel((a02-a01).subs(approx)-difference)==0
assert s.expand(M1.subs({C:-B*H,U:-3*B*H-B*V})
                -Q*(Q*Z+3*H-V+B**2*(3*H+V)))==0
print("Q205j a21, a02-a01 and linear factorization checked")

for i,Y in enumerate((f,M)):
    E=Y-Y.subs(off)
    if i:
        E-=M1+Q*B*(2+A)*(I+2*A)-s.Rational(7,3)*A*B*w**2*a21+Q*A*H+d*w*(C+B*H)
    else:
        E-=f1
    # After the shift I means theta A+2A and V means (theta H-H)/2.
    # n,p,q,T now indicate differences from the displayed rational numbers.
    E=E.subs({V:H+2*V,I:-2*A+I,n:3+n,p:s.Rational(6,5)+p,
              q:s.Rational(2,3)+q,T:s.Rational(3,5)+T})
    coeffs=s.Poly(E,A,I,d,R,C,H,U,V,Z,n,p,q,T,w,B,domain=s.QQ).terms()
    for t in (4,5):
        hits=0
        weights=(1,t-2,1,s.Rational(t-1,2),t-2,t-2,t-1,t-2,t-1,
                 t,t-1,t-1,t-1,0,0)
        for powers,c in coeffs:
            assert sum(powers[:9])>0
            val=s.multiplicity(2,c)
            bound=val+sum(a*b for a,b in zip(powers,weights,strict=True))
            assert bound>=t+i-1, (powers,c,bound)
            hits+=int(bound==t+i-1)
        print("Q205j","M" if i else "f","cutoff",t+i-1,
              "terms",len(coeffs),"at lower bound",hits)
