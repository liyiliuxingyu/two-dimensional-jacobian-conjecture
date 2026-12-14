"""Lifted edge chains on the boundary of a resolved cover, G66."""
from braid7 import (check_degrees, decode, group, one, act, parity, solve,
                    transitive, redirect_stdout, io)
from math import isqrt, prod
from sympy import ZZ, Matrix
from sympy.matrices.normalforms import smith_normal_form
from collections import Counter


def mapping(tree,start=1):
    if not tree:
        return [(start,[])]
    (k,j,w), *rest=tree
    n=k*w
    O=list(range(start,start+n))
    result=[]
    for i in range(k):
        d=(i+j)%k
        wrap=-((i+j)//k)
        paths=O*wrap if wrap>=0 else [-a for a in O[::-1]]*(-wrap)
        if i==((k-1)*j)%k:
            assert d==0
            result.extend((r,paths+y) for r,y in mapping(rest,start))
        else:
            result.extend((start+d*w+a,paths[:]) for a in range(w))
    return result


def chain_test(tree,x,delta):
    n=len(x)
    phi=mapping(tree)
    cols=5*n
    def unit(i,a):
        y=[0]*cols
        y[5*(a-1)+i]=1
        return y
    def lift(i,W):
        v=[0]*cols
        for a in W:
            k=abs(a)-1
            p=x[k][i]
            if a>0:
                v[5*k+i]+=1
            else:
                v[5*k+p]-=1
            i=p
        return i,v
    rel=[]
    branch=[]
    for a,(r,U) in enumerate(phi,1):
        word=U+[r]+[-b for b in U[::-1]]+[-a]
        for i in one:
            j,v=lift(i,word)
            assert i==j
            rel.append(v)
            if x[a-1][i]==i:
                rel.append(unit(i,a))
            elif i<x[a-1][i]:
                branch.append(lift(i,[a,a])[1])
    forest=list(one)
    for a,p in enumerate(x,1):
        i=next(i for i in one if p[i]!=i)
        j=p[i]
        if forest[i]!=forest[j]:
            rel.append(unit(i,a))
            forest=[f if f!=forest[i] else forest[j] for f in forest]
    assert len(set(forest))==1
    W=[]
    a=1
    cycle=set()
    # phi on a transported word conjugates the next arc. Need
    # phi^n(a) = phi^{n-1}(U_a) ... U_{phi^{n-1}a} a ...
    # on lifted chains phi(W)=W by the previous relations.
    for _ in range(n):
        cycle.add(a)
        a,U=phi[a-1]
        W.extend(U)
    assert a==1 and len(cycle)==n
    e=sum(1 if t>0 else -1 for t in W)
    adjust=-2*delta-e  # clockwise base
    assert adjust%2==0
    i=next(i for i in one if x[0][i]!=i)
    j,v=lift(i,W+[1 if adjust>=0 else -1]*abs(adjust))
    assert i==j,(e,j,i)
    def invs(L):
        d=smith_normal_form(Matrix(L),domain=ZZ).diagonal()
        return tuple(abs(int(k)) for k in d if abs(k)!=1)
    return e,adjust,invs(rel),invs(rel+branch),invs(rel+[v])


def reject(E,Z,X):
    # The topological implications are in G67, not assumptions on all links.
    z,x=prod(Z),prod(X)
    assert z>0 and x>0
    if E==1:
        assert x%2==1
        return "even form of rank one required"
    assert E==2
    if isqrt(x)**2!=x:
        return "square required"
    assert z==1 and x==4
    return "odd characteristic evaluation required"


if __name__=="__main__":
    with redirect_stdout(io.StringIO()):
        rows=check_degrees()
    checked=0
    for row in rows:
        tree,ps=decode(row)
        if tree is None:continue
        good={x for P in group if parity(P)==0 for x in solve(tree,P,one) if transitive(x)}
        if not good:continue
        orbits=Counter()
        while good:
            x=min(good)
            orbit={tuple(act(t,a) for a in x) for t in group}
            assert len(orbit)==120 and orbit<=good
            good-=orbit
            orbits[chain_test(tree,x,row[-1])]+=1
        for (e,adjust,open_group,Z,X),num in orbits.items():
            assert e == -row[-2] and adjust == -row[-3]
            print(row[:3],ps,"orbits",num,"exponent",e,"adjust",adjust,
                  "before filling",open_group,"Z",Z,"X",X,reject(row[0],Z,X))
            checked+=num
    print("G66-67: excluded orbits, counting distinct excesses separately:",checked)
    assert checked==17
