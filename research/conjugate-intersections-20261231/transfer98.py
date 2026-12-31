"""G6502--6515. Symbolic checks only. The models are rational."""
from sympy import Matrix, binomial, cancel, diff, expand, factor, symbols

a,m,n,J,t,L,w,v,z,x,y,s,X,Y,b = symbols("a m n J t L w v z x y s X Y b")
V=L+w**2-2*t
Z=w**3-3*t*w
assert Matrix([V,Z]).jacobian([t,w]).det()==6*t
assert Matrix([V,Z]).jacobian([L,w]).det()==3*(w**2-t)
U=expand((V-L)**3-Z**2)
assert expand(U-3*t**2*w**2+8*t**3)==0
assert expand(U-3*t**2*(V-L)+2*t**3)==0
assert expand((b-w)*(b**2+w*b-2*w**2+6*t)-b**3+3*(V-L)*b-2*Z)==0
print("determinants, minimal equation and two remaining roots: OK")

# With P=v^m z^n, Q=J v^(1-m) z^(1-n)/(m-n), dP wedge dQ=J dv wedge dz.
# At infinity Y0=P^(1/N) ~ w. Use [w^-1](PQ)' P^(-j/N)/j.
N=2*m+3*n
D=expand(diff(V*Z,w))
def coefficient(j):
    total=0
    for u in range((5-j)//2+1):
        for h in range((5-j)//2+1-u):
            total += (D.coeff(w,j-1+2*(u+h))*binomial(-j*m/N,u)*(L-2*t)**u
                      *binomial(-j*n/N,h)*(-3*t)**h)
    return factor(J*total.expand(func=True)/(j*(m-n)))
coeffs=[coefficient(j) for j in range(1,6)]
expected=[3*J*m*L**2/(2*N**2)-3*J*t**2/N,0,-3*J*L/N,0,2*J/(N-5*n)]
for j,(value,test) in enumerate(zip(coeffs,expected),start=1):
    assert cancel(value-test)==0
    print("rational test Y0 power",j,value)

# Use X^(2a+1)=X/t^2 with t=X^(-a), avoiding symbolic powers.
assert cancel(-N*(-1/(6*a*J))*coeffs[0]*x/t**2
              +x/(2*a)-m*L**2*x/(4*a*N*t**2))==0

rows=0
for k in range(2,13):
    for e in range(1,k):
        W=-X**(k+e)/3-X**(2*k+1)*Y/(6*k)
        V1=V.subs({w:W,t:X**(-k)})
        Z1=Z.subs({w:W,t:X**(-k)})
        assert cancel(Matrix([V1,Z1]).jacobian([X,Y]).det()-1)==0
        assert expand(Z1-X**e-X**(k+1)*Y/(2*k)-W**3)==0
        assert W.expand().coeff(X,2*k)==0
        assert k+1-e>=2
        rows+=1
print("local Laurent charts",rows)
print("No global polynomial Keller input is provided by these rational checks.")
