"""Row 13. Jets at the special point over a split prime.
The ranks give nonzero minors in characteristic zero, by reduction.
"""
from itertools import permutations, combinations_with_replacement as comb
from math import prod


def red(M):
    a=[[v%p for v in row] for row in M]
    piv=[]
    for j in range(len(a[0])):
        k=len(piv)
        i=next((i for i in range(k,len(a)) if a[i][j]),None)
        if i is None:
            continue
        a[i],a[k]=a[k],a[i]
        a[k]=[v*inv(a[k][j])%p for v in a[k]]
        for i in range(len(a)):
            if i!=k:
                a[i]=[(x-a[i][j]*y)%p for x,y in zip(a[i],a[k])]
        piv.append(j)
    return a,piv


def inv(v):
    return pow(v,-1,p)


def times(a,b):
    return [sum(a[i]*b[k-i] for i in range(k+1))%p for k in range(5)]


def reciprocal(v):
    r=[inv(v[0])]
    for i in range(1,5):
        r.append(-sum(r[i-j]*v[j] for j in range(1,i+1))*r[0]%p)
    return r
def data(I,H,others):
    a=[(v-I)*inv(v-H)%p for v in others]
    def A(z):
        u,r=z*H-I,z-1
        return z*z*(u*u-r*r)*inv(H*H-1)%p
    def B(z):
        u,r=z*H-I,z-1
        return z*(u**3-3*u*r*r+c*r**3)*inv(H**3-3*H+c)%p
    def D(z):
        return prod(z-b for b in a)%p
    assert (A(1)*B(1)*D(1))%p
    rat=A(1)**2*D(1)*inv(B(1)**3)%p
    assert all((A(z)**2*D(z)-rat*B(z)**3+rat*z**3*(z-1)**9)%p==0 for z in range(15))
    l=[prod(x-y for y in a if x!=y) for x in a]
    u=[A(x)*inv(k)**2%p for x,k in zip(a,l)]
    k=[B(x)*inv(y)**2%p for x,y in zip(a,l)]
    assert all(u+k)
    return a,u,k


def jac(params,P,t):
    a,u,k=P
    if t==0:
        b=[0]+params[:2]
        v=params[2:5]
        h=[0]+params[5:7]
        aux=[[1,0,0,0,0]]*3
    if t==1:
        b=params[:3]
        v=params[3:6]
        h=[0]*3
        aux=[[1,j,0,0,0] for j in params[6:9]]
    if t==2:
        b=[params[0]]*3
        v=params[1:4]
        d=params[7]
        h=[d*j%p for j in a]
        aux=[[1,j,(m-d)%p,-j*d%p,(d*d-d*m)%p] for j,m in zip(params[4:7],params[8:11])]
    poles=[[x,y,z,0,0] for x,y,z in zip(a,b,h)]
    f,g=[[[0]*21 for _ in range(5)] for _ in range(2)]
    f[0][0]=f[0][1]=g[0][0]=g[0][1]=1
    # Normalize the pure polynomial part at z=0 through orders 3 and 2.
    # At higher orders use the actual residue contribution, with no correction.
    for i,r in enumerate(poles):
        L=aux[i]
        for j,s in enumerate(poles):
            if j!=i:
                L=times(L,[x-y for x,y in zip(r,s)])
        R=reciprocal([1-r[0],-r[1],-r[2],0,0])
        V=reciprocal(r)
        w=R
        for j in range(21):
            coeff=[x+y for x,y in zip(w,V)] if j==0 else w
            A=times(L,coeff)
            for h0,entry in enumerate(times(A,[u[i],v[i],0,0,0])):
                f[h0][j]+=(times(times(L,w),[u[i],v[i],0,0,0])[4] if j==0 and h0==4 else entry)
                g[h0][j]+=(times(L,w)[h0] if j==0 and h0>=3 else A[h0])*k[i]
            w=times(w,[-x for x in R])
    def at(n,j):
        return sum((3-i)*f[i][l]*(j+1-l)*g[n-i][j+1-l]
                   -(2-n+i)*g[n-i][l]*(j+1-l)*f[i][j+1-l]
                   for i in range(n+1) for l in range(j+1))%p
    return [[at(i,j) for j in range(20)] for i in range(5)]


def dot(a,b):
    return sum(i*j for i,j in zip(a,b))%p


def unit(k,n):
    return [int(i==k) for i in range(n)]


def mul(a,b,n):
    return [sum(a[k]*b[i-k] for k in range(i+1))%p for i in range(n)]


def sub(a,b,f=1):
    return [(x-f*y)%p for x,y in zip(a,b)]


def evaluation(W):
    A,J,K,L=W[0][8:],W[1][4:],W[2],W[3]
    R=sub(mul(A,K,12),mul(J,J,12),inv(4))
    U=sub(mul(J,R,12),[0]*4+mul(mul(A,A,8),L,8),2)
    V=sub(mul(J,U,12),mul(R,R,12))
    V=sub(V,[0]*8+mul(mul(mul(A,A,4),A,4),W[4],4),-4)
    return R[:4],U[4:8],V[8:12]


def kernel(M):
    R,piv=red(M)
    free=[i for i in range(len(R[0])) if i not in piv]
    cols=[]
    for k in free:
        v=unit(k,len(R[0]))
        for i,j in enumerate(piv):
            v[j]=-R[i][k]%p
        cols.append(v)
    return list(zip(*cols))


def mon(n,d):
    return list(comb(range(n),d))


def coefficients(n,d,fun):
    m=mon(n,d)
    M=[]
    for row in m:
        pt=[row.count(i) for i in range(n)]
        M.append([prod(pt[j] for j in u)%p for u in m]+fun(pt))
    R,idx=red(M)
    assert idx==list(range(len(m)))
    return list(zip(*(u[len(m):] for u in R)))


def macaulay(n,eqs):
    for D in range(3,9):
        mons=mon(n,D)
        idx={m:i for i,m in enumerate(mons)}
        L=[]
        for d,eq in eqs:
            if d>D: continue
            mm=mon(n,d)
            for a in mon(n,D-d):
                inds=[idx[tuple(sorted(a+m))] for m in mm]
                for row in eq:
                    u=[0]*len(mons)
                    for i,k in zip(inds,row):
                        u[i]=k
                    L.append(u)
        rank=len(red(L)[1])
        if rank==len(mons):
            return D,rank
    return -1,rank-len(mons)


def test(P,t):
    n,m=[(5,2),(9,0),(7,4)][t]
    W=[jac(unit(i,n+m),P,t) for i in range(n+m)]
    top=W[0][0]
    assert not any(top[:8]) and top[8]
    M=list(zip(*(w[1] for w in W[:n])))
    N=list(zip(*(evaluation(w)[0] for w in W[n:])))
    ker=kernel(M[:4])
    dim=len(ker[0])
    out=[dim,len(red(M[:6])[1])]
    if t==0:
        assert dim==1 and len(red(N)[1])==2
        v=[row[0] for row in ker]+[0,0]
        E=evaluation(jac(v,P,t))[0]
        aug=[list(row)+[e] for row,e in zip(N,E)]
        return dim,len(red(N)[1]),len(red(aug)[1])
    if t==1:
        eq=coefficients(dim,2,lambda pt:evaluation(jac([dot(row,pt) for row in ker],P,t))[0])
        more=coefficients(dim,3,lambda pt:evaluation(jac([dot(row,pt) for row in ker],P,t))[1])
        k=kernel(M[:6])
        def half(x):
            W=jac([dot(row,x) for row in k],P,t)
            J=W[1][6]
            return W[2][:4]+[(8*top[8]*W[2][4]-3*J*J)%p]
        half2=coefficients(3,2,half)
        return out,macaulay(dim,[(2,eq),(3,more)]),macaulay(3,[(2,half2)])
    if t==2:
        R,piv=red([list(r)+unit(i,4) for i,r in enumerate(N)])
        out.append(len(red(N)[1]))
        if piv!=[0,1,2,3] or dim>3:
            return out
        def residual(pt,idx):
            v=[dot(row,pt) for row in ker]
            E=evaluation(jac(v+[0]*4,P,t))[0]
            h=[-dot(row[4:],E)%p for row in R]
            Z,U,V=evaluation(jac(v+h,P,t))
            assert not any(Z)
            return (U,V)[idx]
        eq=coefficients(dim,3,lambda x:residual(x,0))
        eq4=coefficients(dim,4,lambda x:residual(x,1))
        ker=kernel(M[:6])
        v=[row[0] for row in ker]
        E=evaluation(jac(v+[0]*4,P,t))[0]
        h=[-dot(row[4:],E)%p for row in R]
        W=jac(v+h,P,t)
        return out,macaulay(dim,[(3,eq),(4,eq4)]),(8*top[8]*W[2][4]-3*W[1][6]**2)%p


if __name__=="__main__":
    p,c=181,56
    roots=[x for x in range(p) if x not in (1,p-1) and ((x**3-3*x+c)**3-(c+2)**3)%p==0]
    assert (3*c*c+4)%p==0 and len(roots)==5
    print("prime",p,"c",c,"arms",roots)
    for I,H in permutations(roots,2):
        P=data(I,H,[v for v in roots if v!=I and v!=H])
        a,b,d=test(P,0),test(P,1),test(P,2)
        print(I,H,a,b,d)
        assert a==(1,2,3)
        assert b==([5,6],(4,70),(3,10))
        assert d[:2]==([3,6,4],(6,28)) and d[2]
