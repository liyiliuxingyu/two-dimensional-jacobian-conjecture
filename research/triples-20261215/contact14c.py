"""G196e-g. Symbolic principal parts and a finite check of the equality case."""
from itertools import product
from flint import fq_default_ctx, fq_default_poly_ctx
import sympy as sp

if not __debug__:
    raise RuntimeError("Enable assertions")


def local():
    h,a,b,c,d,z,y0,v0=sp.symbols("h a b c d z y0 v0")
    t=h+a**2
    Y=c*a/h+y0
    V=c*t/h+v0
    # Terms of positive order in the regular parts do not affect the poles.
    f=sp.expand(h**2*(t*Y.diff(h)+V*Y))
    lead=a**3*(c+c**2)
    simple=a*c*(1+c+v0+a*y0)
    assert sp.Poly(f.coeff(h,0)-lead,a,c,modulus=2).is_zero
    assert sp.Poly(f.coeff(h,1)-simple,a,c,y0,v0,modulus=2).is_zero
    other=d*a*a/(a*a+b*b)+a*d*b/(a*a+b*b)
    num=sp.fraction(sp.together(other-d*a/(a+b)))[0]
    assert sp.Poly(num,a,b,d,modulus=2).is_zero
    # C t^(i-1) / ((1+t^g)(1+t^q)), at a root of both factors.
    # After taking out the double pole, truncate each factor to first order.
    j,k,l=sp.symbols("j k l")  # i-1, (g-1)/2, (q-1)/2
    pole=z*a**4*(1+j*h/a**2)/((1+k*h/a**2)*(1+l*h/a**2))
    assert pole.subs(h,0)==z*a**4
    err=pole.diff(h).subs(h,0)-z*a**2*(j+k+l)
    assert sp.Poly(sp.cancel(err),z,a,j,k,l,modulus=2).is_zero
    print("G196e and G196g principal parts checked over F_2")


def sample(degree,g,q):
    F=fq_default_ctx(2,degree,"a")
    R=fq_default_poly_ctx(F)
    t=R.gen()
    omegas=[x for x,m in (t*t+t+1).roots() if m==1]
    assert len(omegas)==2 and q%2 and not g%q
    Delta=1+t**g
    roots=[a for a,m in Delta.roots() if m==1]
    inner=[a for a in roots if a**q==1]
    assert len(roots)==g and len(inner)==q
    for j in range(q):
        lam=sum((z**j/(1+z) for z in inner if z!=1),F.zero())
        assert lam==F(((q-1)//2+(j-1 if j else 0))%2)
        if j:
            i=j
            orbit=set()
            while i not in orbit:
                orbit.add(i)
                i=2*i%q
            assert {k%2 for k in orbit}=={0,1}
    # Use all c_a in {omega,omega^2} at the odd roots,
    # c_a=1 at the even roots as required by a binomial S.
    A0=B0=R.zero()
    pieces=[]
    for a in roots:
        factor=Delta.exact_division(t+a*a)
        if a**q!=1:
            A0=A0+factor*a
            B0=B0+factor*t
        else:
            pieces.append([(factor*(a*w),factor*t*w) for w in omegas])
    count=hits=0
    for mask in product(range(2),repeat=q):
        A,B=A0,B0
        for choices,bit in zip(pieces,mask):
            v,w=choices[bit]
            A=A+v
            B=B+w
        for c0 in [0,1]:
            # Y=A/Delta, V=B/Delta+c0. P=(1+t^q)*Delta^2, d=0.
            S=t*(1+t**q)*(t*(A.derivative()*Delta+A*Delta.derivative())
                          +(B+c0*Delta)*A)
            supp=[i for i,v in enumerate(S.coeffs()) if v!=0]
            count+=1
            eq=(g==q and len(set(mask))==1 and c0==(q-1)//2%2)
            assert (len(supp)==2)==eq
            if eq:
                assert supp==[(3*q+1)//2,(5*q+1)//2]
                hits+=1
    print("degree",degree,"g",g,"q",q,"tested",count,"binomial",hits)


if __name__=="__main__":
    local()
    for d,g,q in [(2,1,1),(2,3,3),(4,5,5),(6,7,7),(6,9,9),
                  (4,15,1),(4,15,3),(4,15,5),(6,21,7),(6,63,9)]:
        sample(d,g,q)
