"""Check an infinite family at selected odd sizes, and the two-cluster leading cost."""
from fractions import Fraction as Q
from math import prod
from sympy import symbols, diff, simplify


def bn(x,n):
    return prod(((x-i)/(i+1) for i in range(n)),start=Q(1))


def check(a):
    c=Q(a,2)
    h=bn(c,a)
    # coefficient on the inner U=w^(2a)+w^(a-1) in H0(U^1/2)
    tail={}
    for j in range(a+2):
        e=a*a-(a+1)*j
        tail[e]=bn(c,j)
    for j in range(2):
        e=-a-(a+1)*j
        tail[e]-=h*bn(-Q(1,2),j)
    assert all(tail.get(-j,0)==0 for j in range(1,2*a+1))
    value=2*bn(c+1,a+1)/(a+2)-2*h*bn(Q(1,2),1)
    assert value==-2*a*tail[-2*a-1]==-a*h/(a+1)!=0
    # P*Q'-(a/2)*P'*Q.  Exponents and coefficients kept separately.
    result={}
    for i in [2*a,a-1]:
        for j,x in tail.items():
            if j>=0:
                e=i+j-1
                result[e]=result.get(e,0)+(j-c*i)*x
    result={i:x for i,x in result.items() if x}
    assert result=={a-1:(1-c*(a-1))*bn(c,a-1)}
    assert result[a-1] and tail[1]
    assert bn(c,(a+1)//2)!=0 and h
    print("a",a,"V_1",value,"e",2*a+1,"rho",a,"points >=",(a+1)//2)


for a in list(range(3,20,2))+[25,41,81,153]:
    check(a)


x,a,b,u,v,r=symbols("x a b u v r",nonzero=True)
N1,N2=r*a,r*b
K=N1**2/(N1+N2)
force=u*v-N1*N2*x**2/(2*(N1+N2))
def deriv(g):
    return diff(g,x)-b*u/(a*x)*diff(g,u)
for f,y in [(deriv(force),0),(deriv(deriv(force)),-N1*N2*(2+b/a)/(N1+N2))]:
    assert simplify(f.subs(v,-K*x**2/u)-y)==0
print("two-center force: derivative and Hessian OK")
