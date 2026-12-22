"""Second certificate calculation: Schur complements and exact integral products.
Uses the original graph input, no graph search or dynamic program from ruled17/cycle17.
"""
from ast import literal_eval
from pathlib import Path
from collections import Counter
from fractions import Fraction as Q
import sympy as sp
from graph17 import cases, graphs

folder=Path(__file__).resolve().parent


def read_proofs():
    rulings=[]
    for line in (folder/"ruled.log").read_text().splitlines():
        if " bounds " not in line:
            continue
        data,tail=line.split(" bounds ")
        pair,moves=tail.split(" proof ")
        rulings.append((literal_eval(data),*map(int,pair.split()),literal_eval(moves)))
    cycles=[]
    for line in (folder/"cycle.log").read_text().splitlines():
        if " genus " not in line:
            continue
        left,v=line.split(" L ")
        desc,genus=left.rsplit(" genus ",1)
        a,cap=desc.split(" N ")
        tag,status=a.rsplit(" ",1)
        cycles.append((literal_eval(tag.replace(") (","), (",1)),status,int(cap),
                       int(genus),literal_eval(v)))
    return iter(rulings),iter(cycles)


def contract(M,K,order):
    n=M.rows
    for j in range(1,len(order)+1):
        sub=order[:j]
        A=M.extract(sub,sub)
        # Previously contracted block is unimodular; test new square and K
        # by determinant quotient and orthogonalization.
        assert A.det()==(-1)**j
        x=A.inv() * K.extract(sub,[0])
        assert x[-1]==1
    ids=[i for i in range(n) if i not in order]
    a=M.extract(ids,ids)
    k=K.extract(ids,[0])
    if order:
        v=M.extract(ids,order)
        T=v*M.extract(order,order).inv()
        a=a-T*v.T
        k=k-T*K.extract(order,[0])
    return a,k,ids


def admissible(M,K,ruling,b):
    order,idx,sq=ruling
    A,k,ids=contract(M,K,order)
    j=ids.index(idx)
    assert A[j,j]==sq and k[j]+sq==-2
    U=[i for i in range(A.rows) if i!=j and A[j,i]]
    V=[i for i in range(A.rows) if i!=j and A[j,i]==0]
    if not U or any(A[i,i]>=0 or k[i]+A[i,i]!=-2 for i in V):
        return False
    d=int(sum(A[j,i] for i in U))
    if sq==1:
        W=U+V
        z=3*d+sum(k[i] for i in W)
        q=d*d-sum(A.extract(W,W))
        r=b+len(U)
        return z>=r and z<=q<=r-1+(z+1-r)**2 and (q-z)%2==0
    assert sq==0
    tgt=int(sum(A.extract(U,U)))+d*(sum(int(k[i]) for i in U)+2*d)
    if tgt<0:
        return False
    # Enumerate possible sums for each number of steps instead of step counts
    # for each total. Never use the numerical skip in the forward search.
    total=b+len(U)+len(V)-1
    Vcost=sum(k[i] for i in V)
    ncomp=-(sum(A.extract(V,V))+Vcost)/2 if V else 0
    if V and (ncomp!=int(ncomp) or not 1<=ncomp<=len(V)):
        return False
    bottom=total-len(V)-Vcost-ncomp
    possible={0}
    inc={i*(d-i) for i in range(1,d//2+1)}
    for step in range(total+1):
        if step>=bottom and tgt in possible:
            return True
        possible={s+a for s in possible for a in inc if s+a<=tgt}
        if not possible:
            break
    return False


def inspect():
    rulings,cycles=read_proofs()
    stats=Counter()
    for lab,row,rec in cases():
        if len(rec[0])>2 or rec[3]:
            continue
        for g in graphs(row,rec):
            stats["graphs"]+=1
            n=g.n
            M=sp.diag(*g.sq)
            for i,adj in enumerate(g.adj):
                for j in adj:
                    M[i,j]=1
            K=sp.Matrix([-2-i for i in g.sq])
            assert M==M.T and sum(M)-sum(g.sq)==2*n-2
            assert M.det(method="domain-ge")==g.det
            assert (K.T*M.inv(method="DM")*K)[0]==g.proj
            w=sp.Matrix(g.mu)
            assert (w.T*M*w)[0]==Q(row[3],row[0]*row[1])
            low=next((b for b in range(1,row[3]-1) if 10-n-b<g.proj),None)
            if low is None:
                stats["projection"]+=1
                continue
            if g.H==1:
                assert min(g.poles)>=2 and n>=2
                stats["transverse"]+=1
                continue
            data,a,top,move=next(rulings)
            assert data==g.data and low==a
            if move:
                stats["rulings"]+=1
                for b in range(max(1,top+1),row[3]-1):
                    assert not admissible(M,K,move,b), (lab,move,b)
            else:
                assert top==row[3]-2
            if top<low:
                stats["rank excluded"]+=1
                continue
            name,tag,N,genus,L=next(cycles)
            assert name==(lab,g.data) and min(L)>=0 and max(L)>0
            D=sp.Matrix(L)
            assert (D.T*(M*D+K))[0]==2*genus-2
            if g.H is None:
                assert lab==(3,1) and N==6 and list(M*D)==[0]*6+[1,0,0,0]
                assert g.sq==[-2]*10
            else:
                assert g.H==N and (M*sp.Matrix(g.poles)+K)==sp.eye(n)[:,g.root]*N
                assert max((N+1)*u-c for u,c in zip(L,g.poles))<=N
            assert (genus>=1)==(tag=="cycle")
            stats[tag]+=1
    assert not list(rulings) and not list(cycles)
    assert stats==Counter(graphs=341,projection=18,transverse=182,rulings=90,
                          cycle=80,next=20,**{"rank excluded":41})
    print("SymPy",sp.__version__,sorted(stats.items()))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    inspect()
