"""G121. Enumerate possible paired contacts using only integer arithmetic."""
from itertools import product
import sympy as sp

if not __debug__:
    raise RuntimeError("Assertions must remain enabled")

def pairs():
    for s,t,j,k in product(range(1,8), repeat=4):
        if (s,j) > (t,k) or s*j + t*k != 7:
            continue
        for d,f,i in product(range(30),repeat=3):
            if (j==1 and d) or (k==1 and f):
                continue
            a,ar=divmod(6*j-2+2*d-t*i,s+1)
            b,br=divmod(6*k-2+2*f-s*i,t+1)
            if ar or br or s*s*a+t*t*b+2*s*t*i!=29:
                continue
            A,B,C=3*j*j-5*a,3*k*k-5*b,3*j*k-5*i
            if A>0 and B>0 and A*B>C*C:
                yield s,t,j,k,d,f,i,a,b

expected=[
    (1,1,1,6,0,6,4,0,21),
    (1,1,2,5,0,2,8,1,12),
    (1,1,3,4,0,0,10,3,6),
    (1,1,3,4,0,2,8,4,9),
    (1,2,5,1,3,0,4,13,0),
    (1,3,4,1,0,0,4,5,0),
]

if __name__=="__main__":
    rows=list(pairs())
    assert rows==expected
    print("G121 paired contacts (s,t,j,k,d,f,I,a,b):",len(rows))
    for row in rows:
        print(*row)
    m=[v for v in product(range(8),repeat=4)
       if sum(v[:3])==7 and v[2]==v[3] and sum(v)==8 and
       sum(j*j for j in v)==20]
    assert m==[(3,3,1,1)]
    print("G121 multiplicities",m[0])
    z,v,a,b,c,d,e=sp.symbols('z v a b c d e')
    P=(v-a)*(v-b)
    J=z**3+c*z**2*P+d*z*P**2+(e-v)*P**3
    assert sp.Poly(J,v).degree()==7
    period=sp.integrate(J,(v,a,b))
    assert sp.expand(period).coeff(z,3)==b-a
    print("G121 normalized residue",sp.expand(period).coeff(z,3))
