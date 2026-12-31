"""Unshifted equations and coefficient matrices for the two number fields."""
from flint import nmod_mpoly_ctx,nmod_mat,fmpq
from functools import lru_cache
from math import isqrt
prime=1000003
assert all(prime%i for i in range(2,isqrt(prime)+1))
factors={2:[264925,-12314320,150568768],3:[-12319,886776,-21614592,179830784]}
values={2:[['1'], ['0', '1'], ['84808911/56613856768', '-387044619/35383660480'], ['80377483005/2378425966876736', '-908905188753/1486516229297960'], ['3203353725903/21035988464041291552', '-43534370227149/13147492790025807220']],
        3:[['1'], ['0', '1'], ['1229/9035776', '52051/1129472', '-706/1103'], ['1419251/28336193536', '-4732019/3542024192', '118491/13836032'], ['6733184851/5687187387449344', '-35293297107/710898423431168', '1531235883/2776946966528']]}
def at(poly,x,p):
    total=0
    for v in reversed(poly):
        c=fmpq(v)
        total=(total*x+int(c.p)*pow(int(c.q),-1,p))%p
    return total

def first(d,x,p=prime):
    f=factors[d]
    small={2:11,3:5}[d]
    assert f[-1]%small and all(at(f,i,small) for i in range(small))
    assert f[-1]%p and at(f,x,p)==0
    e=[at(t,x,p) for t in values[d]]
    assert e[:2]==[1,x] and e[4]!=0
    # Solve w^i of H^2-E-w C^3=0 at zero and check the whole Wronskian.
    c=[1]
    def mul(a,b,i):return sum(v*b[i-j] for j,v in enumerate(a) if 0<=i-j<len(b))%p
    def make():
        return [sum((1+4*i-m)*v*e[m-i] for i,v in enumerate(c) if 0<=m-i<5)%p for m in range(12)]
    def diff(m,h):
        return (mul(h,h,m)-(e[m] if m<=4 else 0)-sum(v*mul(c,c,m-i-1) for i,v in enumerate(c)))%p
    for i in range(1,8):
        c.append(-diff(i,make())*pow(2*(1+3*i),-1,p)%p)
    h=make()
    assert c[-1] and h[-1] and all(not diff(i,h) for i in range(23))
    return c,h

def system(d,x,z,p=prime,alpha=None):
    C0,H0=first(d,x,p)
    t=2*z-1
    names=['w']+['r'+str(i) for i in range(z+1)]+['L']+['g'+str(i) for i in range(t)]
    ctx=nmod_mpoly_ctx.get(tuple(names),p,"lex")
    w,*v=ctx.gens()
    R=sum(v[i]*w**i for i in range(z+1))
    L=v[z+1]
    g=sum(v[z+2+i]*w**i for i in range(t))
    C,H=[sum(x*w**i for i,x in enumerate(a)) for a in (C0,H0)]
    A,h=w*C,w*H
    der=lambda y:y.derivative("w")
    assert C*H+3*w*der(C)*H-2*w*C*der(H)==1
    D=w**2*(der(C)*R-C*der(R)*pow(2,-1,p))
    r,rem=divmod(w**2*R-3*h*D,A)
    assert not rem and der(A)*r-3*der(D)*h-A*der(r)+D*der(h)==0
    def coef(f):
        out={}
        for m,v in f.terms():
            out.setdefault(int(m[0]),{})[(0,)+m[1:]]=v
        dic={i:ctx.from_dict(e) for i,e in out.items()}
        return lambda i:dic.get(i,ctx.constant(0))
    cuts=[]
    if alpha is not None:
        # Solve the highest three terms of P, Q before using the unshifted row.
        assert t>=3 and (2*t*C0[7]*alpha**2-3*H0[11])%p==0 and alpha%p
        T=D//w**2
        assert T*w**2==D
        n=18+t
        m=13+t
        E=coef(w**5*T**4)
        P0=alpha*(coef(T)(6+z))**2
        Q0=2*t*C0[7]*pow(3*H0[11],-1,p)*P0
        assert P0*Q0==E(n+m)
        ps,qs=[P0],[Q0]
        for i in (1,2):
            u=-sum((2*i-2*t-7*k)*C0[7-k]*ps[i-k]+3*H0[11-k]*qs[i-k] for k in range(1,i+1))
            b=E(n+m-i)-sum((ps[k]*qs[i-k] for k in range(1,i)),ctx.constant(0))
            slope=(2*i-2*t)*C0[7]
            det=(2*i-4*t)*C0[7]*P0
            pi,rem=divmod(u*P0-3*H0[11]*b,det)
            assert not rem
            qi,rem=divmod(slope*b-Q0*u,det)
            assert not rem
            assert slope*pi+3*H0[11]*qi==u and Q0*pi+P0*qi==b
            ps.append(pi)
            qs.append(qi)
        top=sum(a*w**(m-i) for i,a in enumerate(qs))
        gtop=top//C**2
        g=gtop-gtop%w**(t-3)+g%w**(t-3)
        assert all(coef(g*C**2)(m-i)==qs[i] for i in range(3))
        cuts=names[-3:]
    G=der(D**2//A)+g
    rhs=4*der(D)*r-2*D*der(r)-4*L-3*h*G
    src=coef(rhs)
    bound=12+2*z
    k=[]
    for i in range(bound+1):
        err=src(i)-sum((1+3*j-2*i)*C0[j]*k[i-j] for j in range(1,min(7,i)+1))
        k.append(err*pow(1-2*i,-1,p))
    K=sum(a*w**i for i,a in enumerate(k))
    high=der(A)*K-2*A*der(K)-rhs
    assert high%w**(bound+1)==0 and high.degrees()[0]<=bound+7
    rows=[coef(high)(i) for i in range(bound+1,bound+8)]
    # Polynomial quotients are defined before imposing the remainder equations.
    lp,rr=divmod(D*der(K)-der(D)*K+r*G,A)
    end=K*G+2*D*lp
    assert rr%w==0
    for var in names[z+3:]+['L']:
        f=next((f for f in rows if f.derivative(var)),None)
        if f is None:continue
        rows.remove(f)
        a=f.derivative(var)
        assert a.is_constant()
        b=f*pow(int(a.leading_coefficient()),-1,p)
        rows=[q-q.derivative(var)*b for q in rows]
        def sub(q):
            q2=q.derivative(var).derivative(var)*pow(2,-1,p)
            y=q-q.derivative(var)*b+q2*b**2
            assert not y.derivative(var)
            return y
        rr=sub(rr)
        end=sub(end)
        cuts.append(var)
    active=[(i,1 if s[0]=='r' else 2) for i,s in enumerate(names) if i and s not in cuts]
    out=[(2,g) for g in rows if g]
    out+=[(u,t) for u,q in [(3,rr),(4,end)] for co in [coef(q)]
          for j in range(1,q.degrees()[0]+1) for t in [co(j)] if t]
    eq=[]
    for degree,g in out:
        row=[]
        for m,a in g.terms():
            assert sum(m[i]*b for i,b in active)==degree and not m[0] and not any(m[names.index(c)] for c in cuts)
            row.append((tuple(int(m[i]) for i,_ in active),int(a)))
        eq.append((degree,row))
    return tuple(v for i,v in active),eq
@lru_cache(None)
def mons(weights,k):
    if k==0:return [(0,)*len(weights)]
    if not weights or k<0:return []
    return [(i,)+m for i in range(k//weights[0]+1) for m in mons(weights[1:],k-i*weights[0])]
def mac(w,eq,k,p=prime):
    cols=mons(w,k)
    index={m:i for i,m in enumerate(cols)}
    rows=[(m,u) for d,u in eq for m in mons(w,k-d)]
    M=nmod_mat(len(rows),len(cols),p)
    for i,(m,u) in enumerate(rows):
        for e,b in u:M[i,index[tuple(i+j for i,j in zip(m,e))]]=b
    return M
import numpy as np
def residue(A,p):
    return nmod_mat(A.tolist(),p)
def kernel(M,p):
    E,r=M.rref(inplace=True)
    piv=[]
    j=0
    for i in range(r):
        while E[i,j]==0:j+=1
        piv.append(j)
        j+=1
    free=sorted(set(range(E.ncols()))-set(piv))
    N=np.zeros((E.ncols(),len(free)),dtype=np.int64)
    N[free]=np.eye(len(free),dtype=np.int64)
    for i,j in enumerate(piv):
        N[j]=[int(E[i,k]) for k in free]
    N[piv]=(-N[piv])%p
    return free,N

def overlap6(d,p,x,sign):
    wt,S=system(d,x,6,p,sign)
    assert wt==(1,)*7+(2,)*3
    matrix=mac(wt,S,6,p)
    print('A6 size',matrix.nrows(),matrix.ncols())
    assert (matrix.nrows(),matrix.ncols())==(2368,1732)
    free,N=kernel(matrix,p)
    idx={m:i for i,m in enumerate(mons(wt,6))}
    def shifts(j):
        return [idx[tuple(x+int(i==j) for i,x in enumerate(m))] for m in mons(wt,5)]
    F=[N[shifts(j)] for j in (0,6)]
    print('data',d,p,x,sign,N.shape)
    assert N.shape==(1732,107)
    H=np.concatenate((F[1],(-F[0])%p),axis=1)
    r=residue(H,p).rank()
    print("two copies, dimensions and rank",H.shape,r)
    assert H.shape==(756,214) and r==214
if __name__=="__main__":
    for d,x in [(2,971269),(3,283860)]:
        for z,k in enumerate([2,3,4,6],1):
            w,eq=system(d,x,z)
            M=mac(w,eq,k)
            r=M.rank()
            print("d,x,z,counts,rows,cols,rank",d,x,z,(w.count(1),w.count(2)),
                  [sum(1 for t,_ in eq if t==e) for e in (2,3,4)],M.nrows(),M.ncols(),r)
            assert r==M.ncols() and w[z]==1
    for d,p,x,a in [(2,10099,9202,3466),(3,10139,7738,1353)]:
        assert all(p%i for i in range(2,isqrt(p)+1))
        for sign in (a,p-a):overlap6(d,p,x,sign)
