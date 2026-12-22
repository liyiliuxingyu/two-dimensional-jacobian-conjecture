"""Exact elimination in the two last coefficient tests of G272."""
from math import factorial
import sympy as s

if not __debug__:
    raise RuntimeError("Assertions required")

v,w,z=s.symbols("v w z")
def f(n,t,terms):
    def rec(r,i,l,c):
        if i==0:
            if r==0:
                return c*s.prod(t-j for j in range((n+len(terms)-1)//len(terms),l))
            return s.Integer(0)
        return sum(rec(r-i*k,i-1,l+k,c*terms[i-1]**k/factorial(k)) for k in range(r//i+1))
    return s.cancel(rec(n,len(terms),0,s.Integer(factorial(n))))
def p(n,t,terms):
    return s.cancel(f(n,t,terms)*s.prod(t-i for i in range((n+len(terms)-1)//len(terms)))/factorial(n))


def gcd_pair(a,b):
    c=s.Poly(s.gcd(a,b),z)
    return c.primitive()[1].as_expr()*s.sign(c.LC())


def rowI():
    a=f(5,z,[1,v])
    b=[p(i,z,[1,v]) for i in range(1,5)]
    h=[]
    for n in (8,9):
        num,den=s.fraction(f(n,(3*z+1)/(2*z),b))
        assert not den.has(v)
        assert s.Poly(den,z).is_monomial
        h.append(s.resultant(a,num,v))
    g=gcd_pair(*h)
    assert s.expand(g-z**4*(z-3)**2)==0
    print("G272 I gcd:",s.factor(g))


def rowII():
    a=f(5,z,[1,v,w])
    b=f(6,z,[1,v,w])
    R=s.resultant(a,b,w)
    h=[]
    for n in (9,10):
        G=s.resultant(a,f(n,2*z,[1,v,w]),w)
        h.append(s.resultant(R,G,v))
    g=gcd_pair(*h)
    assert s.expand(g-(z-4)*(z-3)**3*(z-2)**14*(2*z-3)**6*(3*z-4)**11*(3*z-2)**2*(3*z-1))==0
    print("G272 II gcd:",s.factor(g))


if __name__=="__main__":
    rowI()
    rowII()
