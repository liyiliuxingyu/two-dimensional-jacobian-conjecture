"""Independent differentiation and product test in one variable (G837)."""
from flint import nmod_poly
from solve34 import make,prime
from math import prod
from random import Random


def evaluate(poly,x,p):
    return sum(c*prod(pow(a,i,p) for a,i in zip(x,m)) for m,c in poly.items())%p


def audit(n,p,r,rng):
    weights,eq,gamma,polys=make(n,r,p,True)
    w=nmod_poly([0,1],p)
    for trial in range(12):
        vals=[rng.randrange(p) for _ in weights]
        if trial in (0,1):
            vals[-2+trial]=0
        tau,S=vals[-2:]
        def ev(poly):return evaluate(poly,vals,p)
        B,C,E,R=[nmod_poly(list(map(ev,reversed(h))),p) for h in polys]
        assert B==nmod_poly([(-tau*pow(2,-1,p))%p,0,*reversed(vals[:-2]),1],p)
        assert int(C[1])==S and int(R[1])==0
        assert int(R[0])*4%p==tau*tau%p==(-2*int(C[0]))%p
        assert int(R[2*n])==r and int(E[4*n])*r%p==1
        G=ev(gamma)
        assert tau*int(C[2])%p==5*G%p
        g=-3*B-tau
        H=3*B**2+2*tau*B
        K=-B**3-tau*B**2+G*w**2
        assert 3*C-2*w*C.derivative()+5*R==g**2+2*H+S*w
        assert (5*E-2*w*E.derivative()+3*C*R==
                H**2+S*w*H+tau*G*w**2+g*(2*K-S*w*B))
        D=E*R-(K**2-S*w*B*K+tau*G*w**2*B**2)
        assert D==sum(ev(a)*w**(6*n-j) for j,a in eq)
    print('n',n,'p',p,'r',r,'substitutions',trial+1,flush=True)


if __name__=="__main__":
    assert __debug__
    rng=Random(837)
    for n in range(2,9):
        for small in ([True,False] if n<8 else [True]):
            audit(n,*prime(n,small),rng)
