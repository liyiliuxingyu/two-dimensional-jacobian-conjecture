"""G591--592. The ideal of the two cubic residue classes, characteristic three."""
import sympy as S
z=S.Symbol("z")

def system(l):
    x=S.symbols("x0:"+str(l))
    y=S.symbols("y1:"+str(l+1))
    T=z**l+sum(a*z**i for i,a in enumerate(x))
    V=sum(a*z**i for i,a in enumerate(y,1))
    A=(z*sum(a**3*z**(3*i) for i,a in enumerate(y,1))+
       z**2*sum(a**3*z**(3*i) for i,a in enumerate(x+(1,))))
    J=S.Poly(T*A,z)
    def red(f):
        return S.Poly(f,*x,*y,modulus=3).as_expr()
    assert S.Poly(A-z*V**3-z**2*T**3,z,*x,*y,modulus=3).is_zero
    co=[-1]
    for i in range(1,2*l+2):
        co.append(red(sum(co[j]*co[i-j] for j in range(1,i))+J.nth(i)))
    q=sum(a*z**i for i,a in enumerate(co))
    H=S.Poly(q*(q+1)+J.as_expr(),z)
    assert all(red(H.nth(i))==0 for i in range(2*l+2))
    assert H.degree()<=4*l+2
    equations=[red(H.nth(i)) for i in range(2*l+2,4*l+3)]
    quot,rem=S.div(q*V,T,z)
    assert S.expand(q*V-quot*T-rem)==0 and S.degree(rem,z)<l
    equations+=[red(S.Poly(rem,z).nth(i)) for i in range(l)]
    return equations, x+y

def check(l):
    equations,variables=system(l)
    g=S.groebner(equations,*variables,modulus=3,order="grevlex")
    assert list(g)==[S.Integer(1)]
    print("d",3*l+2,"variables",len(variables),"equations",len(equations),"basis",list(g))

if __name__=="__main__":
    for l in (1,2):
        check(l)
