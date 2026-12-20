"""G183f. General pivot and weight restrictions in the pure odd case."""
import sympy as sp
from odd13 import equations, check

if not __debug__:
    raise RuntimeError("Enable assertions")


def pivot():
    # Here z=w^n. The specialization to eta and e_n contributes to
    # F_{3n} and the eta^2 coefficient of F_{2n}; n>=11.
    z,y,h,g=sp.symbols("z y h g")
    n=3*(y-1)**2/(4*y**2)
    E=z+h
    D=(y*z**2-h**2)/4+g*h*z
    F=16*(2*n*z*D*sp.diff(D,z)-3*D**2)+24*(E-h)*E*D-3*E**4+6*h*E**3
    A=sp.Poly(sp.cancel(F),z,h)
    assert not A.coeff_monomial(z**4)
    linear=A.coeff_monomial(z**3*h)
    assert sp.cancel(linear+6*(y-1)*(g*(y+3)-y)/y)==0
    c=A.coeff_monomial(z**2*h**2).subs(g,y/(y+3))
    target=3*(y+1)*(y**3+5*y**2+11*y-9)/(y*(y+3)**2)
    assert sp.cancel(c-target)==0
    print("G183f pivot",sp.factor(c))


def verify27():
    roots=(-pow(20,-1,127)%127,pow(28,-1,127))
    assert roots==(19,59)
    for lam in roots:
        print("n 27 p 127 lambda",lam,flush=True)
        w=tuple(range(12,2,-1))
        _,eq=equations(27,127,lam,w)
        for d in (48,70,99):
            assert check(w,eq,d,127)
            keep=[j for j,u in enumerate(w) if d%u]
            drop=[j for j,u in enumerate(w) if not d%u]
            eq=[(t,{tuple(m[j] for j in keep):a for m,a in f.items() if not any(m[j] for j in drop)}) for t,f in eq]
            w=tuple(w[j] for j in keep)
        assert not w
        for i,j in ((1,2),(1,3),(1,4),(1,5),(2,3),(2,4),(2,5)):
            w=(*range(12,5,-1),j,i)
            _,eq=equations(27,127,lam,w)
            assert check(w,eq,42,127)


if __name__=="__main__":
    pivot()
    verify27()
