"""Top degree layers of the critical identity after a nonconstant linear P."""
from math import gcd
from flint import fmpq as Q, fmpq_poly as Poly
b = Poly([0,1])

def layer_check(q,m):
    r=m-q
    top = {1:3,2:2,3:0}[r]
    assert q>=3 and 2*q-top>1 and m<2*q and m%2 and gcd(m,q)==1
    # Entry (n,j) represents degree D-n with z exponent j, D determined by array.
    f,U,G,W,raw,red={},{},{},{},{},{}
    def put(n,j,p):
        assert p.degree()<=n
        f[n,j]=p
        U[n,j]=p*(q-n-j)
        G[n,j]=p*Q(m-j,m)
        W[n,j]=U[n,j]-G[n,j]
    put(0,0,Poly([1]))

    def product(A,B,n,j):
        if n<0 or j<0:
            return Poly()
        return sum((A[t,k]*B[n-t,j-k] for t in range(n+1)
                    for k in range(max(0,j-q+n-t),min(j,q-t)+1)
                    if (t,k) in A and (n-t,j-k) in B),Poly())

    def value(n,j):
        # Unreduced numerator, including the b term from the preceding layer.
        v=product(U,W,n,j)-q*(q-1)*product(G,G,n,j)
        v-=product(U,W,n,j-1)+b*product(U,W,n-1,j)
        # l,j0 with l+j0-m=j; replace z^(m-1) by F_z/m.
        for t in range(n-r+1):
            s=n-r-t
            for j0 in range(1,min(q-s,m-2)+1):
                l=j+m-j0
                if l>=m-1 and (t,l) in raw:
                    v+=raw[t,l]*f[s,j0]*Q(j0,m)
        return v

    for n in range(top+1):
        for j in range(min(q-n,m-2)+1):
            if n+j:
                # coefficient of the unknown is -(2q-1)*(n+j*r/m)
                put(n,j,value(n,j)*Q(m,(2*q-1)*(n*m+j*r)))
        for j in range(2*q-n+1):
            p=value(n,j)
            assert p.degree()<=n
            if j>=m-1:
                raw[n,j]=p
            elif j<=q-n:
                assert not p
            elif p:
                red[n,j]=p

    # No condition at order q+1 is assumed: test the actual residual entries.
    H=Poly()
    record=[]
    for (n,j),p in red.items():
        R=H.gcd(p)
        if not H or R.degree()<H.degree():
            record.append((2*q-n-j,j,p.degree(),R.degree()))
        H=R
        if H.degree()==0:
            break
    assert H.degree()==0,(q,m,record)
    return record

def run(bound):
    total=0
    for q in range(3,bound+1):
        for r in (1,2,3):
            m=q+r
            if m<2*q and m%2 and gcd(q,m)==1:
                print(q,m,layer_check(q,m))
                total+=1
    print("all gcd checks over QQ OK", total)

run(32)
