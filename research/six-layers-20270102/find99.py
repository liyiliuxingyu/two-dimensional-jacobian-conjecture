"""Optional search. Independent certificate check in fiber113.py uses no flint."""
from functools import lru_cache
from pathlib import Path
from collections import defaultdict
P=29
def value(m,j):return (m//(64**(j-2)))%64
@lru_cache(None)
def wt(m):return sum(j*value(m,j) for j in range(2,6))
@lru_cache(None)
def monomials(d,n=5):
    if d<0:return ()
    if n==1:return (0,) if not d else ()
    return monomials(d,n-1)+tuple(x+64**(n-2) for x in monomials(d-n,n))

def terms():
    c=11*pow(7,-1,P)%P
    gvars=[0,0,1,64,4096,262144]
    h=[{0:1}]
    for i in range(1,13):
        r=defaultdict(int)
        for j in range(1,min(i,5)+1):
            y=gvars[j]
            for m,z in h[i-j].items():
                r[m+y]+=((c+1)*j-i)*z
        h.append({m:z*pow(i,-1,P)%P for m,z in r.items() if z%P})
    return h[9:]
def quotient():
    # Order by decreasing weight, then increasing code.
    L=terms()
    B=[]
    piv={}
    ranks=[]
    for d in range(34):
        prev=len(piv)
        for j,f in enumerate(L,9):
            for x in monomials(d-j):
                q={m+x:a for m,a in f.items()}
                while any(wt(m)==d for m in q):
                    t=min(m for m in q if wt(m)==d)
                    if t not in piv:
                        inv=pow(q[t],-1,P)
                        piv[t]={m:z*inv%P for m,z in q.items()}
                        break
                    a=q[t]
                    for m,z in piv[t].items():
                        b=(q.get(m,0)-a*z)%P
                        if b:q[m]=b
                        else:q.pop(m,None)
        r=[m for m in monomials(d) if m not in piv]
        ranks.append(len(r))
        B.extend(r)
    assert len(B)==99 and ranks[29:]==[0]*5 and B[0]==0
    print("quotient ranks",*ranks)
    R={}
    import flint as fl
    for d in range(34):
        for m in sorted(monomials(d),reverse=True):
            if m not in piv:
                R[m]=fl.nmod_poly([0]*B.index(m)+[1],P)
            else:
                r=fl.nmod_poly([],P)
                for v,z in piv[m].items():
                    if v!=m:r=r-R[v]*z
                R[m]=r
    def row(v):return list(map(int,v.coeffs()))+[0]*(99-len(v))
    M=[fl.nmod_mat([row(R[m+64**j]) for m in B],P) for j in range(4)]
    for i,A in enumerate(M):
        for H in M[:i]:assert A*H==H*A
    return B,M
def sep():
    import flint as fl
    B,M=quotient()
    for shift in range(29):
        A=M[0]+M[1]*shift
        f=A.charpoly()
        if f.gcd(f.derivative()).degree()==0:break
    else:raise ValueError("separator")
    V=fl.nmod_mat([[1]+[0]*98],P)
    K=[]
    for i in range(99):
        K.append(list(map(int,V.tolist()[0])))
        V=V*A
    I=fl.nmod_mat(K,P).inv()
    def poly(M):return fl.nmod_poly((fl.nmod_mat([M.tolist()[0]],P)*I).tolist()[0],P)
    factors=f.factor()[1]
    print("separator",shift,sorted((h.degree(),e) for h,e in factors))
    return shift,f,[poly(A) for A in M]

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    shift,H,U=sep()
    assert shift==0
    labels=["H","g2","g3","g4","g5"]
    table="".join(t+"\t"+" ".join(map(str,p.coeffs()))+"\n"
                  for t,p in zip(labels,[H,*U]))
    target=Path(__file__).with_name("points99.tsv")
    if target.exists():
        assert target.read_text(encoding="ascii")==table
    else:
        with target.open("x",encoding="ascii",newline="\n") as f:f.write(table)
    print("point table matched")
