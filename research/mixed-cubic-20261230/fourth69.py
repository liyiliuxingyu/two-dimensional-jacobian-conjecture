"""Compare two powers with independent exponent and transverse degree."""
from sympy import cancel, factor, Rational, symbols, resultant, expand

h, b, n, alpha = symbols("h b n alpha")


def lower(p, terms):
    """Return p times the coefficients of a multiple of F^(p-1)."""
    s1, s2 = n*terms[n], (2*p-n+1)*terms[n-1]
    values = {n-1: (2*b*s2-s1)/(4*b-1), n-2: (2*s1-s2)/(4*b-1)}
    values[n] = p*terms[n]-values[n-1]-b*values[n-2]
    for j in (n-1, n-2):
        values[j-2] = cancel((j*values[j]-(p-j)*values[j-1])/(b*(2*p-j)))
    return values



w,c=symbols('w c')
red={n:2*w+h+1,alpha:w+h/3}
H=1-4*b
T=H/(2*alpha-n+1)
A={n:b,n-1:-2*b}
B={n:w*H/n-b*c+2*b,n-1:2*b*c-1}
Y=lower(alpha-1,A); Z=lower(alpha-Rational(2,3),B)
for j in [n-3]:
    Y[j-2]=cancel((j*Y[j]-(alpha-1-j)*Y[j-1])/(b*(2*(alpha-1)-j)))
def norm(v):
    return factor(v.subs(red))
A2=(n*B[n]-(alpha-Rational(2,3)-n+1)*B[n-1])/(b*(2*alpha-Rational(4,3)-n+2))
A3=(n-1-alpha-2*b*(n-1))/(b*(2*alpha-n+1))
E2=norm(A2+c+A3-w*T/b)
assert E2==0
J={i:c**2*Y[i]/2+c*Y[i-1]+Y[i-2]/2+c*Z[i]+Z[i-1] for i in (n,n-1,n-2,n-3)}
X0=norm(J[n-3]-w*(w-1)*T/(2*b**2))
X1=norm(J[n-2])
X2=norm(3*(n-1)*J[n-1]+(3*(n-2)-(3*alpha-4))*J[n-2]-3*H*w*(w-1)/(2*b))
X3=norm(3*n*J[n]+(3*(n-1)-(3*alpha-4))*J[n-1]+b*(3*(n-2)-2*(3*alpha-4))*J[n-2]+c*w*H)
assert X3==0 and cancel(X2+b*(h+2)*X0)==0
P=cancel(6*b**2*(4*b-1)*X0)
Q=cancel(-6*b*(4*b-1)*X1)
assert expand(P)==P and expand(Q)==Q
print("P =",P)
print("Q =",Q)
L=cancel(P*Q.coeff(c,2)-Q*P.coeff(c,2))
D=h**2+3*h*w+h+w
assert cancel(resultant(P,Q,c)-
              81*b**4*(4*b-1)**4*(D**2-3*h*(h+1)**2*(h+2*w)*(4*b-1)))==0
B=(1+D**2/(3*h*(h+1)**2*(h+2*w)))/4
C=(2*h**2+5*h*w+2*h+3*w)/(2*b*(h+1)*(h+2*w))
assert cancel(L.coeff(c,1)-18*b**3*(4*b-1)**2*(h+1)*(h+2*w))==0
assert cancel(L.subs(c,C).subs(b,B))==0
assert cancel(P.subs(c,C).subs(b,B))==0
assert cancel(Q.subs(c,C).subs(b,B))==0
assert cancel(2*b*C-1-D/((h+1)*(h+2*w)))==0
print("Resultant, coefficient of c in the reduction, and unique candidate checked")
