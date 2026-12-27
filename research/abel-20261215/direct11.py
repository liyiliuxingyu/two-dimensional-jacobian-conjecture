"""G154. Use a full rank at one weight and specialize the survivors."""
from flint import nmod_mat
from abel11 import profiles, monomials, specialize, isqrt


def full(weights, eqs, d, p):
    # Encoding is additive on the relevant monomials and has no carries.
    def key(m):
        return sum(x << (i*bits) for i,x in enumerate(m))

    bits = d.bit_length()
    columns = {key(m):i for i,m in enumerate(monomials(weights,d))}
    nr = sum(len(monomials(weights,d-t)) for t,_ in eqs)
    nc = len(columns)
    print("weights",weights,"degree",d,"rows",nr,"columns",nc,flush=True)
    assert nr >= nc > 0
    A = nmod_mat(nr,nc,p)
    i = 0
    for t, polynomial in eqs:
        entries = [(key(m),c) for m,c in polynomial.items()]
        for m in monomials(weights,d-t):
            offset = key(m)
            for j,c in entries:
                A[i,columns[offset+j]] = c
            i += 1
    assert i == nr
    print("entries loaded",flush=True)
    rank = A.rank()
    print("rank",rank,flush=True)
    assert rank == nc


def prove(n, prime, lam, targets):
    # With irreducible quadratic, conjugation covers both complex branches.
    assert isqrt(3*n)**2 != 3*n
    w, eq = profiles(n, prime, lam)
    for i,d in enumerate(targets):
        full(w, eq, d, prime)
        keep = [k for k in w if d % k]
        if keep:
            w, eq = specialize(w,eq,keep)
        else:
            assert i == len(targets)-1
            return
    raise AssertionError("variables left")


if __name__ == "__main__":
    prove(8,1151,455,[50,48])
