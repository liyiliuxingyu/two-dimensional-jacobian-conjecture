"""Two independent checks for G4704--4712: rational data and Q(t)."""
from fractions import Fraction
from sympy import symbols, cancel, expand, Poly
from math import comb

def nu(n):
    assert isinstance(n, int) and n
    return (n & -n).bit_length()-1

def ord2(x):
    return nu(x.numerator)-nu(x.denominator)

def sigma(n):
    return n.bit_count()

a=[Fraction(0),Fraction(1)]
for i in range(2,121):
    a.append(Fraction(i-1,2*i-1)*sum(a[j]*a[i-j] for j in range(1,i)))
    m=i//2
    assert ord2(a[i])==sigma(m)+1+nu(m) if i%2 else ord2(a[i])==sigma(m)-1
for m in range(1,60):
    assert ord2(a[2*m+1]**2/(a[2*m]*a[2*m+2]))==3+2*nu(m)+nu(m+1)
for m in range(2,513):
    c=sum(1 for j in range(1,m//2+1)
          if sigma(j)+sigma(m-j)-int(2*j==m)==sigma(m))
    assert c%2==1
    assert c==(1 if sigma(m)==1 else (1<<(sigma(m)-1))-1)
print("OK 120 exact rational terms, 59 odd quotients, 511 counts of minimal pairs")

t,u,q=symbols("t u q")
h=2*t-1
N=(h**2+6*h+3)/(2*h**2)
L,A,M,E,J,C=4*t**2-10*t+1,4*t**2-7*t+1,4*t**2-6*t+1,8*t**2-11*t+2,20*t**2-26*t+5,t**2-t+1
F=64*t**8+288*t**7-1488*t**6+1904*t**5-780*t**4-330*t**3+535*t**2-168*t+15
G=(4096*t**11-7424*t**10-18304*t**9+62272*t**8-67264*t**7+35728*t**6-13384*t**5
   +9136*t**4-7462*t**3+3095*t**2-576*t+39)
b=[comb(2,i) for i in range(6)]
d=[h]
for j,f in enumerate([L,2*A,3*M,2*E,J],1):
    m=1-2*N+j
    assert cancel(h*(m*h+3)-f)==0
    rhs=(m*sum(d[i]*d[j-i] for i in range(1,j))
         +6*sum(b[i]*d[j-i] for i in range(1,j+1))
         +3*sum(b[i]*b[j-i] for i in range(j+1)))
    d.append(cancel(-h*rhs/(2*f)))
assert cancel(d[3]*L**3*A*M+8*h**7*C)==0
assert cancel(d[4]*L**4*A**2*M*E+3*h**7*F)==0
assert cancel(d[5]*L**5*A**2*M*E*J+18*h**7*G)==0
assert cancel(d[4]**2*16*C*A*E*G-d[3]*d[5]*J*F**2)==0
print("OK 5 steps in Q(t), d3, d4, d5 and cross product identically")

R=(4*q+1)*t**2-4*(q+1)*t+q+1
assert expand((1-2*(2*q+1))*h**2+6*h+3+4*R)==0
assert expand(R.subs(t,1+u)-((4*q+1)*u**2+(4*q-2)*u+q-2))==0
for i in (0,1):
    v=[int(f.subs(t,i))%2 for f in (C,J,L,M,A,E,F,G)]
    assert v==[1]*4+[1-i,i,1-i,1-i]
    print("t =",i,"mod 2; CJLMAEFG",v)
for f,coeffs in [(F,[40,-88,-575]),(G,[-48,628,933])]:
    poly=Poly(f.subs(t,1+u),u,domain="ZZ")
    assert [poly.nth(i) for i in range(3)]==coeffs
    print("translation orders",list(map(nu,coeffs)))
