"""Rebuild the scalar obstruction before and after normalization in nmod_poly."""
from flint import nmod_poly
from rank28 import split, obstruction
from math import prod
from random import Random


def evaluate(poly,x,p):
    return sum(c*prod(pow(a,i,p) for a,i in zip(x,m)) for m,c in poly.items())%p


def run():
    total=0
    rng=Random(560)
    for N in range(3,8):
        p,roots=split(N)
        w=nmod_poly([0,1],p)
        for L in roots:
            _,eq,g,rows=obstruction(N,L,p)
            for j in range(10):
                vals=tuple(rng.randrange(p) for _ in range(N-2))+(j*rng.randrange(1,p)%p,)
                beta=vals[-1]
                B=nmod_poly([(-beta*pow(2,-1,p))%p,0,*reversed(vals[:-1]),1],p)

                def ode(D,G=0,T=0):
                    Z=D*D
                    return (3*Z-w*Z.derivative()-(6*B**2+3*beta*B-G*w)*D+
                            3*(B**4+beta*B**3-G*w*B**2-T*beta*w**2*B-T*G*w**3))

                def solve(f,i):
                    a=int(f(0)[i])
                    b=int(f(1)[i])
                    return -a*pow(b-a,-1,p)%p

                D=L*w**(2*N)
                for i in range(2*N-1,1,-1):
                    x=solve(lambda a:ode(D+a*w**i),2*N+i)
                    D+=x*w**i
                D-=beta**2*pow(4,-1,p)%p
                G=solve(lambda a:ode(D-a*w,a),2*N+1)
                D-=G*w
                assert G==evaluate(g,vals,p)
                A=ode(D,G)
                Bcol=A-ode(D,G,1)
                assert A.degree()<=2*N
                reference={i:(evaluate(a,vals,p),evaluate(b,vals,p)) for i,a,b in rows}
                for i in range(2*N+1):
                    assert (int(A[i]),int(Bcol[i]))==reference.get(4*N-i,(0,0))
                checks=set()
                for i,(a,b) in reference.items():
                    if i<3*N-2:
                        checks.add((i,a))
                    if b or i>=3*N-2:
                        for k,(u,v) in reference.items():
                            if 3*N-2<=k<i:
                                checks.add((i+k-2*N+2,(a*v-u*b)%p))
                for m,a in eq:
                    assert (m,evaluate(a,vals,p)) in checks

                u=rng.randrange(1,p)
                R=ode(D,G,G)
                H=D*u*u
                X=B*u
                b=beta*u%p
                h=G*u*u%p
                rhs=(3*H**2-w*(H**2).derivative()-(6*X**2+3*b*X-h*w)*H+
                     3*(X**4+b*X**3-h*w*X**2-h*b*w**2*X-h*h*w**3))
                assert R*(u**4%p)==rhs
                total+=1
        print("Direct differential equations checked for both roots, N",N)
    print("Finite substitution audits",total)


if __name__=="__main__":
    run()
