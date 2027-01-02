"""Check G4184 by integer polynomial Bareiss determinants at nonpositive h."""
from pathlib import Path
import sys
from flint import fmpz_poly

path=Path(__file__).resolve().parent.parent if __file__!="<stdin>" else Path("research")
sys.path.insert(0,str(path/"mixed-cubic-20261230"))
from seven69 import P,U4,W4,U5,W5,b,h,exceptional
from long69 import obtain


def rows(f,x):
    m,n=f.degrees()[:2]
    d=f.subs({"h":x}).to_dict()
    return [fmpz_poly([d.get((i,j,0,0),0) for j in range(n+1)])
            for i in range(m,-1,-1)]


def det(f,g):
    """The input arrays always include slots for zero leading coefficients."""
    m,n=len(f)-1,len(g)-1
    z=fmpz_poly([])
    A=[[z]*i+v+[z]*(k-1-i) for v,k in [(f,n),(g,m)] for i in range(k)]
    d=fmpz_poly([1])
    sign=1
    for i in range(m+n-1):
        j=next((j for j in range(i,m+n) if A[j][i]),None)
        if j is None:
            return z
        if j!=i:
            A[i],A[j]=A[j],A[i]
            sign=-sign
        pivot=A[i][i]
        for j in range(i+1,m+n):
            a=A[j][i]
            for k in range(i+1,m+n):
                p,r=divmod(A[j][k]*pivot-A[i][k]*a,d)
                assert not r
                A[j][k]=p
        d=pivot
    return sign*A[-1][-1]


def main():
    E,F=exceptional()
    K,L=obtain()
    z,t=b.n,h.n
    for g,r,s,k,l,factor,c in [
        (U4,22,35,1,8,E*K,645700815),(W4,26,40,1,8,F*K,19131876),
        (U5,33,41,2,10,E*L,-7531454306160),(W5,31,46,2,10,F*L,-223154201664)]:
        target=c*factor*z**r*(4*z-1)**s*t**7*(3*t-1)**k*(3*t+1)**l
        D=g.degrees()[0]*P.degrees()[2]+P.degrees()[0]*g.degrees()[2]
        assert target.degrees()[2]<=D and target.degrees()[0]==target.degrees()[3]==0
        for a in range(D+1):
            assert det(rows(P,-a),rows(g,-a))==rows(target,-a)[0]
        print("Degree bound",D,"distinct evaluations",D+1,"in Z[b]")


if __name__=="__main__":
    main()
