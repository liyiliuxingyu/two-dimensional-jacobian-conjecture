"""Independent symbolic checks for the length and weight computations."""
import sympy as S
def check(name,term):
    assert S.cancel(term)==0,name
    print(name,'ok')
c,p,q,r,L,d,t,M,N=S.symbols("c p q r L d t M N")
k=2*c-1
e=k-1
d=2*L+k*r
t=L+c*r
N=2*c*q
p=((c-1)*d-t)/L-q
z=q*L/d
D=2*p*q*k*L/d
mass=(e-1)*N-D+2
check('G1710a',mass/N-(1-1/c-L/(c*d)+(2-1/c)*z+1/(c*q)))
def two(term):
    return term.subs({q:2*d}).subs({L:1})
check('G1716 total',two(mass-(5-3/c)*N+2))
check('G1716 ratio',two(p/q-(e/4-1-t/(2*d))))
check('G1716 surplus',two(((e-1)*N-2*c*p)/e-mass/20
                            -N/2-t*N/(2*d*e)-3*N/(20*c)-S.Rational(1,10)))
e,d,b,h,r,j,g=S.symbols('e d b h r j g')
m=h*d
M=m*b
rho=r/b
H=g*d*b
delta=(e*r+b-M-H)/(h+g-1)
second=(M+h*delta)/r
check('G1720',second-h/(h+g-1)*(e-(d-1)/rho))
check('G1721',m*(e-1)-d*g-(e*m-d-m/second*(e-(d-1)/rho)))
mu=(d-1)*(m/rho-1)+d*(h-1)*(second-1)
check('G1723a',(mu-r*second+1).subs({h:2,b:1}).subs(r,d))
check('G1723b',(mu-d*second-1).subs({h:2,b:1}).subs(r,d-1))
check('G1729a',((g+1)*r*second/2-e*r-1+d).subs({h:2,b:1}))
v,a,w,x=S.symbols('v a w x')
check('G1726',(L+v*a)*w*a-(g*L+w*a)*v*a-L*(w-g*v)*a)
check('G1728, four',40*x*((x-1)/40-(S.Rational(1,4)-1/x))-(x*x-11*x+40))
check('G1728, three',60*x*((2*x-1)/60-(S.Rational(1,3)-1/x))-(2*x*x-21*x+60))
check('G1733',2*x*(3*x/2+960/x-76)-(x-24)*(3*x-80))
