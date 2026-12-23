"""G584--589. Explicit identities and independent small polynomial tests."""
from itertools import product
import sympy as S
from flint import nmod_poly as Poly

def scale():
    z,r,t,d,p,v,a,c=S.symbols("z r t d p v a c")
    # r^4=3; Delta=d^2; B=d*a/r; c represents B(0)/d.
    U=d**2*p
    B=d*a/r
    w=t*z
    old=(3*U**2-2*z*U*d**2*v-
         (6*B**2-6*d*c*B-w)*U+
         3*(B**4-2*d*c*B**3-w*B**2+2*d*c*w**2*B-w**3))
    alpha=t/d**2
    lam=6*c*t**2/(r*d**2)
    mu=3*t**3/d**4
    new=(3*p**2-2*z*p*v+alpha*z*p+a**4+lam*z**2*a-mu*z**3-
         2*r**2*a**2*p+2*r**3*c*a*p-2*r*c*a**3-r**2*alpha*z*a**2)
    numerator=S.cancel(old/d**4-new).as_numer_denom()[0]
    assert S.rem(numerator,r**4-3,r)==0
    print("Scaled equation including mixed terms verified")
    P,Q,T,U,V,H,alpha,lam,mu=S.symbols("P Q T U V H alpha lam mu")
    pp=P**3+z*Q**3+z**2*T**3
    aa=U**3+z*V**3+z**2*H**3
    f=S.Poly(z*pp*(pp.diff(z)+alpha)+aa**4+lam*z**2*aa-mu*z**3,
             z,P,Q,T,U,V,H,alpha,lam,mu,modulus=3)
    kept=S.Poly.from_dict({k:r for k,r in f.terms() if k[0]%3==0},
                          f.gens,modulus=3)
    expected=aa**3*U**3+z**3*(alpha*T**3+lam*V**3-mu)
    assert S.Poly(kept.as_expr()-expected,*f.gens,modulus=3).is_zero
    print("Critical residue identity verified")

def small():
    # Exhaust f,g in F3[z] with deg f <= 9 for critical case, deg g <= 4 and z^2|g.
    # Group by the negated right side to avoid recomputing pairs.
    z=Poly([0,1],3)
    def key(x):
        return tuple(map(int,x.coeffs()))
    count={k:0 for k in ("homogeneous","endpoint","b0")}
    for alpha in range(3):
        muvalues=range(3) if alpha else [0]
        lookup={}
        for v in product(range(3),repeat=3):
            A=Poly([0,0,*v],3)
            for lam in range(3):
                for mu in muvalues:
                    sr=-(A**4+lam*z**2*A-mu*z**3)
                    lookup.setdefault(key(sr),[]).append((A,lam,mu))
        for co in product(range(3),repeat=9):
            P=Poly([co[0],(-alpha)%3,*co[1:]],3)
            if not P:continue
            left=z*P*(P.derivative()+alpha)
            for A,lam,mu in lookup.get(key(left),[]):
                if not alpha and not lam:
                    # This loop has imposed P_1=0; general case checked below.
                    continue
                assert P.degree()%3!=2
                count["endpoint"]+=1
                if alpha==1 and not lam and not mu and not co[0] and A:
                    assert not P.derivative().derivative()
                    assert {i%3 for i,v in enumerate(A.coeffs()) if v}=={1,2}
                    count["b0"]+=1
    lookup={key(-(Poly(list(v),3)**4)) for v in product(range(3),repeat=5)}
    for v in product(range(3),repeat=10):
        P=Poly(list(v),3)
        if P and key(z*P*P.derivative()) in lookup:
            assert len({i%3 for i,c in enumerate(v) if c})==1
            count["homogeneous"]+=1
    assert all(count.values())
    G=1-z**2
    P=-z*G**4
    A=z**2*G
    assert P.derivative()+1==z**6
    assert not (z*P*(P.derivative()+1)+A**4)
    print("Bounded F3 checks",count)
    print("Unrestricted P_1 in homogeneous test and degree-nine boundary passed")

if __name__=="__main__":
    scale()
    small()
