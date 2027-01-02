"""Highest forms and modular linear systems for G849."""
import sympy as s
from collections import defaultdict
from flint import nmod_mat
from solve34 import mons, flint_rank


def scalar_top(r,b,c):
    # a=1
    d=s.Rational(4*r+2,3*r)
    e=((8*r+3)*b+(r+1)*d)/(6*r+1)
    l=(4*(3*r+1)*c-2*r*e+(5*r+2)*b*d)/(9*r+2)
    m=(-(5*r+1)*l+(2*r+1)*b*e+3*(3*r+1)*d*c)/(3*(4*r+1))
    x=-2*(4*r+1)*m-r*b*l+2*(3*r+1)*e*c
    y=-(4*r+1)*b*m+(3*r+1)*l*c
    return [s.cancel(v) for v in (d,e,l,m,x,y)]


def mod(x,p):
    n,d=s.fraction(s.cancel(x))
    return int(n)*pow(int(d),-1,p)%p


def reductions(r,beg=101,end=251):
    b,c=s.symbols('b c')
    *_,x,y=scalar_top(r,b,c)
    t=s.Poly(x,c)
    assert t.degree()==1
    h,j=t.all_coeffs()
    P=s.Poly(s.cancel(h**2*y.subs(c,-j/h)),b,domain=s.QQ)
    assert P.degree()==5 and s.gcd(P,s.Poly(h,b)).degree()==0
    a=P.clear_denoms(convert=True)[1].primitive()[1]
    for fac,_ in a.factor_list()[1]:
        assert fac.is_irreducible
        for p in s.primerange(max(beg,12*r+5),end):
            if int(fac.LC())%p==0:continue
            cc=[int(d)%p for d in fac.all_coeffs()]
            def val(t):
                v=0
                for a0 in cc:v=(v*t+a0)%p
                return v
            found=False
            for v in range(p):
                if val(v): continue
                H=mod(h.subs(b,v),p)
                if not H: continue
                w=-mod(j.subs(b,v),p)*pow(H,-1,p)%p
                d,e,l,m,u,z=[mod(k,p) for k in scalar_top(r,s.Integer(v),s.Integer(w))]
                assert u==z==0
                if w*m%p==0:continue
                yield int(fac.degree()),int(p),v,w,(1,1,v,w,1,d,e,l,m)
                found=True
                break
            if found:break
        else:
            raise ValueError(("no residue",r,fac))


def deg(r,i): return i*r+1


# Indices 1,2,3 = a,b,c and 5,6,7,8 = d,e,l,m.  0 and 4 = T.
def data(r,j):
    # Group a(0)=d(0), b(0)=e(0). Omit a'(0)=d'(0)=c(0)=m(0)=0.
    variables=[]
    for i in (1,2,3,5,6,7,8):
        h=i%4 if i!=8 else 4
        v=deg(r,h)-j
        if v<0 or v==1 and i in (1,5):continue
        if v==0:
            if i in (1,2):variables.append((i,i+4))
            if i==7:variables.append((7,))
        else:variables.append((i,))
    # All nonconstant powers of T must have zero coefficient.
    rows=[i for i in range(1,7) if deg(r,i)>j]
    return variables,rows


def terms(r,h,j):
    for i in range(4):
        k=h-i
        if not 0<=k<=4:continue
        d,e=deg(r,i),deg(r,k)
        for t in range(max(0,j-e),min(j,d)+1):
            if i==0 and t or k==0 and j-t:continue
            m=(4-k)*(d-t)-(3-i)*(e-j+t)
            if m:yield (m,i,t,4+k,j-t)


def block(r,j,top,p):
    vs,rows=data(r,j)
    def coeff(h,v):
        val=0
        for m,i,l,k,u in terms(r,h,j):
            if l==j and i in v:val+=m*top[k]
            if u==j and k in v:val+=m*top[i]
        return val%p
    M=[[coeff(h,v) for v in vs] for h in rows]
    # Select a basis of rows, then a basis of columns on those rows.
    if not vs:
        return vs,rows,M,[],[]
    L=nmod_mat(M,p)
    def pivots(A):
        R,d=A.rref()
        return [next(k for k in range(R.ncols()) if R[i,k]) for i in range(d)]
    piv=pivots(L)
    sub=pivots(L.transpose())
    assert len(piv)==len(sub)
    return vs,rows,M,piv,sub


def setup(r,top,p):
    assert all(sum(m*top[i]*top[k] for m,i,l,k,u in terms(r,h,0))%p==0
               for h in range(1,7))
    blocks=[]
    free=[]
    for j in range(1,6*r+1):
        v,q,M,b,z=block(r,j,top,p)
        free.extend((j,a) for a in range(len(v)) if a not in b)
        blocks.append((v,q,M,b,z))
    return blocks,free

def assemble(r,top,p):
    blocks,free=setup(r,top,p)
    weights=tuple(j for j,i in free)
    n=len(free)
    zero=(0,)*n
    def const(v):
        return {zero:v%p} if v%p else {}
    def var(k):
        return {tuple(int(i==k) for i in range(n)):1}
    def linear(seq):
        out=defaultdict(int)
        for x,a in seq:
            if x:
                for key,v in a.items():out[key]+=x*v
        return {k:v%p for k,v in out.items() if v%p}
    def mul(a,b):
        if not a or not b:return {}
        q=defaultdict(int)
        for i,x in a.items():
            for j,y in b.items():
                q[tuple(k+l for k,l in zip(i,j))]+=x*y
        return {k:v%p for k,v in q.items() if v%p}
    z={(i,0):const(t) for i,t in enumerate(top)}
    def expr(h,j):
        return linear((a,mul(z.get((i,l),{}),z.get((k,u),{})))
                      for a,i,l,k,u in terms(r,h,j))
    eq=[]
    for j,(vs,rows,M,piv,sub) in enumerate(blocks,1):
        for a,v in enumerate(vs):
            if a not in piv:
                val=var(free.index((j,a)))
                for i in v:z[i,j]=val
        rhs=[expr(h,j) for h in rows]
        if piv:
            A=nmod_mat([[M[k][i] for i in piv] for k in sub],p)
            assert A.det()
            N=A.inv()
            for k,i in enumerate(piv):
                val=linear((-int(N[k,b]),rhs[h]) for b,h in enumerate(sub))
                for u in vs[i]:z[u,j]=val
        for b,h in enumerate(rows):
            a=linear([(1,rhs[b])]+[(M[b][i],z[vs[i][0],j]) for i in piv])
            if b in sub:assert not a
            if a:eq.append((j,a))
    # G is the list of constant coefficients in the Jacobian, i.e. -g_h.
    G=[expr(h,deg(r,h)) for h in range(1,7)]
    assert G[0]==z[1,r+1] and G[1]==z[2,2*r+1]
    def wt(m):return sum(i*j for i,j in zip(m,weights))
    assert all(wt(m)==j for j,f in eq for m in f)
    assert all(wt(m)==deg(r,h) for h,f in enumerate(G,1) for m in f)
    return weights,eq,G,z


def direct():
    print("r deg p b c weights h rows cols rank")
    for r in range(1,7):
        for degb,p,b,c,t in reductions(r):
            w,e,G,z=assemble(r,t,p)
            h=6*r+1
            a,u,v=flint_rank(w,e,p,h) if mons(w,h) else (0,0,0)
            print(r,degb,p,b,c,w,h,u,a,v,flush=True)
            assert a==v


if __name__=="__main__":
    assert __debug__
    direct()
