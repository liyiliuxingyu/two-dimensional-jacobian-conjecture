"""Independent six-column check by direct substitution of both truncated series."""
from math import comb
from flint import fmpq_poly, nmod_poly
from sympy import isprime, sqrt_mod


def run(r,u,ell=0):
    if ell:
        assert isprime(ell) and ell>5*r+2 and (u*u-3*(r+1))%ell==0
        poly = lambda coeff: nmod_poly(coeff,ell)
    else:
        assert u*u==3*(r+1)
        poly = fmpq_poly
    p,q = 3*r+1,2*r+1
    O,I,x = poly([]),poly([1]),poly([0,1])

    def frac(a,b):
        return a*pow(b,-1,ell)%ell if ell else I[0]*a/b

    b = poly([1,1,frac(u*(u+1),2*(2*u*u-3))])
    # Build the binomial expansion rather than using a formula for A.
    a,coef = I,1
    for j in range(1,5):
        coef *= frac(p-(j-1)*q,j*q)
        if ell:
            coef %= ell
        a = (a+(b-I)**j*coef).truncate(5)
    assert a.degree()==3 and b.degree()==2
    T,rem = divmod(a**q-b**p,x**5)
    assert rem==O and T.degree()==6*r-2 and T[0]

    def inv(y):
        g,s,_ = y.xgcd(T)
        assert g==I and (s*y)%T==I
        return s%T

    c = b*inv(a)%T  # c^r
    c = (b*c**2)%T
    # b*c^(2r) = c^(-1)
    c = inv(c)
    assert a*c**p%T==I and b*c**q%T==I
    cp = [I]
    for j in range(r):
        cp.append(cp[-1]*c%T)

    def lin(M,v):
        n = len(M)
        Aug = [list(row)+[w] for row,w in zip(M,v)]
        for j in range(n):
            k = next(k for k in range(j,n) if Aug[k][j].gcd(T)==I)
            Aug[j],Aug[k] = Aug[k],Aug[j]
            w = inv(Aug[j][j])
            Aug[j] = [w*y%T for y in Aug[j]]
            for i in range(n):
                if i!=j:
                    w = Aug[i][j]
                    Aug[i] = [(s-w*y)%T for s,y in zip(Aug[i],Aug[j])]
        assert all(Aug[i][j]==(I if i==j else O) for i in range(n) for j in range(n))
        return [row[n] for row in Aug]

    def lift(f):
        return [poly([int(v)]) if ell else poly([v]) for v in f]

    As,Bs,Zs = [lift(a)],[lift(b)],[x]
    for t in range(1,r+1):
        def trial(w):
            X,Y,Z = As+[w[:3]], Bs+[w[3:5]], Zs+[w[5]]
            # Direct substitution, Horner in z with series in theta.
            def section(U,d,lead):
                out = [O]*(t+1)
                for j in reversed(range(len(U[0]))):
                    out = [sum((out[h]*Z[k-h] for h in range(k+1)),
                               U[k][j] if j<len(U[k]) else O)%T for k in range(t+1)]
                return (out[t]-lead*sum((row[0]*cp[k]*((-1)**(t-k)*comb(d-k,t-k))
                                          for k,row in enumerate(U)),O))%T

            jac = [O]*4
            for k in range(t+1):
                for i,f in enumerate(X[k]):
                    for j,h in enumerate(Y[t-k]):
                        if i+j:
                            jac[i+j-1] += (f*h)*(i*(q-t+k)-j*(p-k))
            return [w%T for w in jac]+[section(X,p,a),section(Y,q,b)]

        zero = [O]*6
        base = trial(zero)
        columns = [[v-y for v,y in zip(trial([I if i==j else O for i in range(6)]),base)]
                   for j in range(6)]
        if t<r:
            sol = lin(list(zip(*columns)),[-v for v in base])
            assert trial(sol)==zero
            As.append(sol[:3])
            Bs.append(sol[3:5])
            Zs.append(sol[5])
        else:
            assert trial(Bs[0]+[O]*3)==base
            alt = list(zip(base,*columns[1:]))
            assert lin(alt,base)==[I]+[O]*5
    return T.degree()


if __name__=="__main__":
    for u in (-3,3):
        print("Q case r=2 u",u,"degree",run(2,u))
    primes = [l for l in range(2000003,2000600,2) if isprime(l)]
    for r in [*range(1,13),16,20]:
        l,roots = next((l,R) for l in primes if (R:=sqrt_mod(3*(r+1),l,all_roots=True)))
        assert len(roots)==2
        print("r",r,"second prime",l,"degrees",[run(r,int(u),l) for u in roots])
    print("The first r-1 matrices are invertible; the final coefficient and augmented ranks are 5, 6.")
