"""Check the coefficient and power-sum arguments in G7328--7347."""
from fractions import Fraction as Q
from itertools import product
from math import comb
from sympy import Matrix, Poly, symbols

def thresholds():
    rows=critical=gap=0
    for k,a in product(range(3,11), range(36)):
        mu=3*k-1
        u,v=k+a*mu,k-1+a*(mu-3)
        beta=Q(u-v,u)
        assert beta==Q(1+3*a,k+a*mu)
        for q in range(1,3*v):
            n=q//3
            j=q*u//(u-v)
            K=k*q+k-2
            exact=k-2-((-q*a)//(1+3*a))
            assert K-j==exact and K-j>=n
            assert q*(u-v)+3*q*u<3*(u-v)*(k*q+k-1)
            bound=v+v*mu-j-n
            assert bound>3*k*v-K-1
            if K-j==n:critical+=1
            rows+=1
        q=3*u-1
        if q//3+q*u//(u-v)>k*q+k-2:gap+=1
    print("q before 3v:",rows,"incidences with one degree spare:",critical)
    print("parameters where the same count fails at 3u-1:",gap)

def reconstruction():
    n=0
    for size in range(1,13):
        for start in range(0,12):
            M=Matrix([[comb(j,r) for r in range(1,size+1)]
                      for j in range(start+1,start+size+1)])
            assert M.det(method="domain-ge")==comb(start+size,size)
            coeff=Matrix([(-1)**i*(i+3) for i in range(size)])
            data=M*coeff
            assert data!=Matrix.zeros(size,1)
            n+=1
    print("invertible binomial matrices:",n)

def coefficients():
    z,t=symbols('z t')
    checked=0
    for r,e,f in product(range(1,7),range(1,5),range(1,5)):
        left=right=(z-1)*(z+2)
        for i in range(1,r+1):
            left*=z-i*t**e
            right*=z+(i+3)*t**e
        for poly in [left,right,left-right]:
            for (j,n),c in Poly(poly,z,t).terms():
                if c:
                    assert n>=max(0,r-j)*e
                    for q in range(0,1+r*e//f):
                        if n<=q*f: assert j>=r-(q*f)//e
                    checked+=1
    print("terms on disks t=tau^(1/f):",checked)

def orbits():
    count=0
    for k,D,d in product(range(3,32),range(1,50),range(2,42)):
        R=k*D
        if R%d==1 and (2*R-D)%d==0:
            assert 2*D<R-1 and (2*D)%d!=0
        if R%d or (2*R-D-1)%d:continue
        assert k%d==0 and (D+1)%d==0
        assert (k-2)*D<R-1
        if k==3:assert d==3
        if k==4 and D==1:assert d==2
        for j in (2,3,4,17,166):
            assert (2*R+(j-1)*D-1-j*D)%d==0
        count+=1
    print("rotation characters:",count)

if __name__=="__main__":
    thresholds()
    reconstruction()
    coefficients()
    orbits()
    print("PASS - finite local checks; no Keller pair constructed")
