"""Explicit geometry of the eight residual graphs. G229--230."""
from itertools import combinations
from resolve17 import check_cases, records, resolve
import sympy as S


def rest():
    for args in records():
        label,row,G,b,items=args
        for i,choice,bx,T,order,why in check_cases(*args):
            if why=="next":
                yield label,row,G,b,bx,items[i],choice,T,order


def model(T):
    I=tuple(i for i,x in enumerate(T.sq) if x is not None)
    A={(i,j):(T.sq[i] if i==j else int(j in T.adj[i])) for i in I for j in I}
    k={i:-2-T.sq[i] for i in I}
    return I,A,k


def contract(T,seq):
    I,A,k=model(T)
    for v in seq:
        assert A[v,v]==k[v]==-1
        I=tuple(i for i in I if i!=v)
        k={i:k[i]-A[i,v] for i in I}
        A={(i,j):A[i,j]+A[i,v]*A[v,j] for i in I for j in I}
    return I,A,k


def check():
    seen=[]
    for label,row,G,b,bx,item,choice,T,order in rest():
        seen.append((label,b))
        I,A,k=model(T)
        print(label,b,bx,"axes",item[0],"choices",choice,"SNC contractions",order)
        print("final",[(i,T.sq[i],T.c[i],sorted(T.adj[i])) for i in I])
        if label==(43,2):
            assert len(I)+bx==14
            assert A[4,4]==A[17,17]==0 and A[4,17]==1
            print("number of centers",len(I)+bx-2)
        elif label==(43,9):
            J,M,K=contract(T,(0,))
            assert len(J)+bx==9 and M[12,12]==1 and K[12]==-3
            U=(1,2,4)
            V=(7,8,9)
            assert [M[i,i] for i in U+V]==[-1,-1,-1,-3,-3,-2]
            assert all(M[12,i]==1 for i in U+V)
            assert all(M[i,j]==int(i in U and j in U) for i,j in combinations(U+V,2))
            print("six lines",U,V,"pole orders",[T.c[i] for i in U+V])
        elif label==(95,4):
            moves={3:(8,7,6),8:(8,7,6,0,1),13:(9,8,7,6,0,1)}[b]
            J,M,K=contract(T,moves)
            assert M[5,5]==1 and K[5]==-3
            W=[i for i in J if i!=5]
            H=[i for i in W if M[5,i]]
            d=sum(M[5,i] for i in H)
            r=bx+len(H)
            lin=3*d+sum(K[i] for i in W)
            sq=d*d-sum(M[i,j] for i in W for j in W)
            assert lin<r or (lin-r+1)**2+r-1<sq
            print("plane",moves,"line 5",d,r,lin,sq)
        elif label==(372,1):
            for n in range(4):
                J,M,K=contract(T,(21,20,19)[:n])
                print("conic",n,M[15,15],K[15],M[15,18])
            assert (M[18,18],K[18],M[15,15],K[15],M[15,18])==(1,-3,-4,4,2)
        elif label in ((401,1),(484,1)):
            U=resolve(G,*item,choice)
            s=U.d[0]
            tip,=[i for i,c in enumerate(U.c) if c==1]
            assert min(c for i,c in enumerate(U.c) if i!=s)>=1
            assert U.sq[s]==(2 if label==(401,1) else 1)
            v=item[0][0][1]
            print("before contractions",U.sq,U.c)
            print("D",s,"square",U.sq[s],"tip",tip,"centers",U.centers)
            assert U.c[next(iter(U.adj[s]))]==2+2*U.sq[s]
            assert sum(dict(m)[0] for h,m,z in U.centers if z<=tip)==choice[0][0]
            assert len([z for h,m,z in U.centers if z<=tip])==(3 if v==4 else 2)
        else:
            raise AssertionError(label)
    assert len(seen)==8


def residues():
    u,x,a=S.symbols('u x a')
    y=a*(u-1)/(a-1)
    f=x*(x-u)*(x-y)**2
    for d,r in [(u,1),(y,0)]:
        F=S.factor(S.integrate(f,(x,0,d))/u**3/(u-1)**4/(u-a)**4)
        res=S.factor(S.residue(F,u,r))
        print("integral",d,F,"residue at",r,res)
        assert res==-1/(5*(a-1)**5)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check()
    residues()
