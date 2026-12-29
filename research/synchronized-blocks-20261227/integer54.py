"""Exact tests of G2653--G2689.  These rational maps have finite poles."""
from fractions import Fraction as F
from math import comb, gcd
from flint import fmpq_poly, fmpz_poly
from sympy import cancel, diff, symbols


def profile(t,J,k,eps):
    D=J*k
    R,E,n=k+1,D+1,t*D+1
    z=fmpz_poly([0,1])
    Q=eps+z**R
    P=z*(Q**t-1)**J
    derivative=(z**t-1)**D
    H=fmpq_poly(derivative).integral()
    actual=H(fmpq_poly(Q))
    assert H(1)!=0 and actual.derivative()==R*P**k
    assert P.degree()==J*t*R+1 and actual.degree()==n*R
    B=1+eps*J*R
    bpoly=P//z**B
    assert bpoly(0)!=0 and P==bpoly*z**B
    A=(Q**t-1)//z**(eps*R)
    assert A(0)!=0 and A.gcd(A.derivative()).degree()==0
    assert bpoly==A**J and A.degree()==(t-eps)*R
    # Each entry below counts one Puiseux truncation in the candidate.
    Blist=[B]+[J]*A.degree()
    select=[eps]+[1]*A.degree()
    e=[1+k*b for b in Blist]
    lengths=[F(v,b) for b,v in zip(Blist,e)]
    assert min(lengths)>k and e[0]==R*(E if eps else 1)
    assert len(e)==1+(t-eps)*R and R*n==1+k*sum(Blist)
    assert t*sum(Blist)==J*t*t+n*t
    assert all(gcd(a,b)==1 for a,b in zip(e,Blist))
    assert all(u==0 or (v%E==0 and (b-J)%E==0)
               for u,v,b in zip(select,e,Blist))
    assert sum(a*b for a,b in zip(select,e))==R*t*E
    y=[(1-F(b,J)*(1-F(E,n))) if a else -F(E,J)*(1-F(1,n))
       for a,b in zip(select,Blist)]
    p=[F(b,n)-F(J,E)*a for b,a in zip(Blist,y)]
    assert sum(y)==F(t*E,n) and p==[1]+[0]*A.degree()
    # Contact matrix: every off-diagonal entry equals k.
    def row_mul(array):
        base=k*sum(array)
        return [base+(v-k)*a for a,v in zip(array,lengths)]
    assert row_mul(Blist)==[n*R]*len(e)
    assert row_mul(y)==[v*I for v,I in zip(lengths,select)]
    assert row_mul(p)==[R-F(J,E)*v*I for v,I in zip(lengths,select)]
    # Sample both open intervals using exact rational depths.
    for d in (F(k,4),F(3*k,4)):
        U,V=R-d,n*R-sum(Blist)*d
        x=J*d/U
        assert 0<x<D and n-t*x==V/U
    for b,v,I,pj in zip(Blist,lengths,select,p):
        d=(k+v)/2
        U,V=R-k-pj*(d-k),1-b*(d-k)
        x=J*d/U
        if I:
            assert D<x<E and E-x==V/U
        else:
            assert V==U and b==1
    assert len(e)-1+eps==t+F(D,J)*((t-1)+1-eps)
    assert (len(e)-1)+eps*R==t*R
    # Genuine finite poles above every nonzero root of A.
    assert A.degree()>0 and actual.gcd(fmpq_poly(A)).degree()==0
    return (n*R,len(e),B,max(e),P.degree())


def exterior(t,J,k,eps):
    # Independent two-variable check.  The last column uses X,Y as
    # base and direction, not as target coordinates.
    X,Y=symbols("X Y")
    q=eps+Y**(k+1)
    p=Y*(q**t-1)**J
    T=p/X
    H=sum((-1)**(J*k-i)*comb(J*k,i)*
          q**(t*i+1)/(t*i+1) for i in range(J*k+1))
    w=H/T**k
    jac=t/T*(diff(T,X)*diff(w,Y)-diff(T,Y)*diff(w,X))
    assert cancel(jac+t*(k+1)*X**(k-1))==0


def main():
    stats=[]
    for t in range(2,11):
        for J in range(1,6):
            for k in range(1,8):
                if gcd(k,t)!=1 or 1+t*J*k<5:
                    continue
                for eps in (0,1):
                    data=profile(t,J,k,eps)
                    stats.append(data)
                    if (t,J,k) in {(4,1,1),(2,2,3),(3,2,1)}:
                        print("t,J,k,center",t,J,k,eps,"M,leaves,B0,e_max,K",data)
    print("exact profiles",len(stats),"maxima",tuple(map(max,zip(*stats))))
    for t,J,k in [(4,1,1),(2,2,1),(3,1,2)]:
        for eps in (0,1):
            exterior(t,J,k,eps)
    print("two-variable logarithmic Jacobians checked",6)
    print("Finite poles verified.  No polynomial counterexample.")


if __name__=="__main__":
    main()
