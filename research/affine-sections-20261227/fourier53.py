"""Finite checks for the derivative of the solution at t=-1."""
from flint import nmod_poly
from sympy import primerange, isprime, primitive_root


def weights(P,Q):
    K=P*P*Q
    # k=P*u, u=P^(-1) mod Q. u covers every residue mod P.
    start=pow(P,-1,Q)
    values=[0]*P
    for j in range(P):
        u=start+j*Q
        k=P*u
        assert 2<=k<K and (1-k)%Q==0
        values[u%P]=k*(K+1-k)
    assert all(values)
    return values


def test(P,Q,powers,ell):
    D=[pow(w,-1,ell) for w in weights(P,Q)]
    c=nmod_poly([(D[i]-D[0])%ell for i in powers],ell)
    R=nmod_poly([ell-1]+[0]*(P-2)+[1],ell)
    return c.gcd(R).degree()==0


def direct(P,Q):
    # Build the rational determinant in the power basis with row 0 eliminated.
    from flint import fmpq, fmpq_mat
    K=P*P*Q
    D=[sum((fmpq(1,k)+fmpq(1,K+1-k) for k in range(P,K,P)
            if k//P%P==i and (1-k)%Q==0),fmpq(0)) for i in range(P)]
    A=fmpq_mat([[D[j*pow(d,-1,P)%P]-D[0] for d in range(1,P)] for j in range(1,P)])
    return A.det()!=0


def main():
    bound=251
    ell=4294967291
    assert isprime(ell) and bound**4+1<ell
    count=direct_count=0
    for P in primerange(3,bound+1):
        g=int(primitive_root(P))
        powers=[pow(g,j,P) for j in range(P-1)]
        assert sorted(powers)==list(range(1,P))
        for Q in primerange(3,P*P):
            if Q==P:
                continue
            if not test(P,Q,powers,ell):
                assert direct(P,Q), (P,Q)
                direct_count+=1
            elif P<=13:
                assert direct(P,Q)
                direct_count+=1
            count+=1
    print("P odd prime <=",bound,"Q odd prime < P^2, distinct")
    print("pairs",count,"modulus",ell,"rational determinant checks",direct_count)
    print("All finite matrices have full rational rank.")


if __name__=="__main__":
    main()
