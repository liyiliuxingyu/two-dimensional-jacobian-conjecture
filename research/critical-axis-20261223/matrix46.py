"""Separate polynomial and integer checks of G1779--1785."""
from sympy import Matrix, Poly, symbols, zeros
x,Z=symbols("x Z")

def rem(u):
    return Poly(u,x,modulus=5).as_expr()

def check(r):
    w=1+(3-r)*x
    f=x+3*x**2 if r==1 else 2*x
    E=lambda a: rem(r*x*a.diff(x))
    g=rem(1-E(f))
    start=rem(x*w**5)
    b=2*r-1
    sig=2*r-3
    exponent=4 if r==1 else 7
    M=zeros(5)
    for j in range(5):
        y=x**j
        h=-E(y)
        a=start
        d=rem(0)
        for i in range(b):
            d=rem(h*E(a)+g*E(d)-(2*i+1)*(a*E(h)+d*E(g)))
            a=rem(g*E(a)-(2*i+1)*a*E(g))
        u=rem(y*g**(2*b+1)+(2*b+1)*f*h*g**(2*b)+sig*d)
        assert rem(f*g**(2*b+1)+sig*a)==0
        quo,rho=Poly(u,x,modulus=5).div(Poly(w**exponent,x,modulus=5))
        assert rho.is_zero
        for (v,),l in quo.terms():
            M[v%5,j]+=int(l)*Z**(v//5)
    expected=Matrix([[1,0,0,0,0],[4,1,0,0,4*Z],[4,1,1,0,0],
                     [0,0,1,1,0],[0,0,2,4,1]])
    if r==2:
        expected=Matrix.eye(5)
        expected[0,4]=-Z
    assert all(Poly(x,Z,modulus=5).is_zero for x in M-expected)
    det=Poly(M.det(),Z,modulus=5)
    assert det==Poly(1+2*Z if r==1 else 1,Z,modulus=5)
    print("r",r,"det",det.as_expr(),"matrix correct")

def nocarry(x,y):
    while x or y:
        if x%5+y%5>=5:
            return False
        x//=5
        y//=5
    return True

if __name__=="__main__":
    check(1)
    check(2)
    for e in range(2,11):
        c=5**e
        high=2*(c-1)**2-1
        choices=[l for l in range(3*c//5+1,c-2) if high%l==0]
        assert not choices
        a=8*5**(e-2)
        assert nocarry(a,5*a)
        print("e c L above 3c/5 n",e,c,choices,5*a+1)
    v=[5,6,8,10,12,15,16,20,25]
    assert all(nocarry(a,5*a) for a in v)
    assert all(4*a>=3*b for a,b in zip(v,v[1:]))
    print("All decimal inputs in the base-five table passed.")
