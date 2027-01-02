"""Optional search for multipliers37.tsv. Python 3.12 and python-flint 0.9.0.
The default replay independently multiplies the table using only the standard library.
A search failure or a change of basis is not a nonexistence proof.
"""
import time
import flint as fl
from pathlib import Path
from itertools import groupby
from functools import lru_cache

def edge(pr=37,k=4):
    r=k-1
    L=2*r-1
    n=3*r-1
    C=fl.nmod_mpoly_ctx.get(tuple("x"+str(i) for i in range(1,n+1)),pr)
    g=[C.constant(1)]+list(C.gens())
    def power(a,N):
        v=[g[0]]
        for m in range(1,N+1):
            v.append(sum(((a+1)*j-m)*g[j]*v[m-j] for j in range(1,min(m,n)+1))*pow(m,-1,pr))
        return v
    E=power(k*pow(r,-1,pr)%pr,6*r)[3*k:]
    w=power(pow(r,-1,pr),5)
    T=power(L*pow(r,-1,pr)%pr,3*L+3)
    inv=lambda n:pow(n,-1,pr)
    D=inv(3*k-4)
    K=r*D
    M=[]
    for i in range(6):
        C1=(r*(r-1)*D**2+K**2*(2-i))*(3-i)*w[i]*inv(2)
        a=(-(r-1)*D-K*(3-i))*(4-i)*w[i-1] if i>=1 else 0
        b=(5-i)*(4-i)*w[i-2]*inv(2) if i>=2 else 0
        c=(4-i)*w[i-1] if i>=1 else 0
        d=(2*inv(L)-(3-i))*w[i]
        e=sum((3-nn-(2+nn-i)*inv(L))*w[nn]*T[3*L-2-nn+i] for nn in range(i+1))
        M.append([C1,a,b,c,d,e])
    def det(M,V):
        if len(M)==1:return M[0][V[0]]
        return sum((-1)**i*M[0][j]*det(M[1:],V[:i]+V[i+1:]) for i,j in enumerate(V) if M[0][j])
    R=det(M,list(range(6)))
    return E+[R]

def scan(pr,k,limit,poly=None,verbose=True):
    start=time.time()
    n=3*k-4
    Q=edge(pr,k) if poly is None else poly
    # expose x_n = 1, keep only weights modulo n
    shift=[i*7 for i in range(n-1)]
    DICT=[1<<i for i in shift]
    @lru_cache(None)
    def monos(d,m):
        if d<0:return []
        if m==0:return [0] if d==0 else []
        return monos(d,m-1)+[x+DICT[m-1] for x in monos(d-m,m)]
    @lru_cache(None)
    def order(d):
        return monos(d,n-1)+(order(d-n) if d>=n else [])
    @lru_cache(None)
    def loc(d):
        return {m:i for i,m in enumerate(order(d))}
    def encode(m):
        return sum(i*v for i,v in zip(m,DICT))
    def wt(m):
        return sum((i+1)*((m>>s)&127) for i,s in enumerate(shift))
    pending=[[] for i in range(limit+1)]
    pivots=[{} for i in range(limit+1)]
    def insert(d,items):
        if d>limit:return
        pending[d].append(items)
    for p in Q:
        terms=[(encode(m),int(c)) for m,c in p.terms()]
        if terms:insert(max(wt(m) for m,c in terms),terms)
    downs=[]
    for step in range(1200):
        d=next((i for i,q in enumerate(pending) if q),None)
        if d is None:return ('not found',step)
        J=loc(d)
        new=pending[d]
        pending[d]=[]
        pred={m:row for h in range(d,-1,-n) for m,row in pivots[h].items()}
        # only take one row per pivot plus any cancellations
        used={}
        extra=[]
        for q in new:
            if isinstance(q,tuple):q=[(j+q[1],c) for j,c in q[0]]
            top=q[0][0]
            if any(J[m]<J[top] for m,c in q):top=min(q,key=lambda z:J[z[0]])[0]
            if top in pred or top in used:extra.append(q)
            else:used[top]=q
        if extra:
            # RREF on the degree slice
            qs=list(pred.values())+list(used.values())+extra
            h,w=len(qs),len(J)
            if h*w>43000000: return ('break',d,h,w)
            A=fl.nmod_mat(h,w,pr)
            for i,q in enumerate(qs):
                for m,c in q:A[i,J[m]]=c
            R,rank=A.rref()
            M=order(d)
            rows={}
            for i in range(rank):
                ix=next(j for j in range(i,w) if R[i,j])
                if M[ix] in pred:continue
                row=[(M[j],int(R[i,j])) for j in range(ix,w) if R[i,j]]
                m=row[0][0]
                if m not in pred:rows[m]=row
        else:
            rows=used
        if verbose and (len(new)>500 or d<10):print(d,len(new),len(used),len(extra),len(J),len(rows),len(pred),round(time.time()-start,2),flush=True)
        for m,row in rows.items():
            if not m:
                downs.append((d,0,row))
                return downs
            de=wt(m)
            if de<d:downs.append((d,de,row))
            assert de<=d and (d-de)%n==0
            assert m not in pivots[de]
            pivots[de][m]=row
            for i,y in enumerate(DICT):
                # all rows with same leading term reachable by several paths
                # previous pivot times a variable is a candidate
                if de+i+1<=limit:
                    insert(de+i+1,(row,y))
    return ('iterations exceeded',)

@lru_cache(None)
def mons(d,n=8):
    if d<0:return []
    if n==0:return [0] if d==0 else []
    x=1<<(7*(n-1)) if n<8 else 0
    return mons(d,n-1)+[a+x for a in mons(d-n,n)]
def pack(m):return sum(j<<(7*i) for i,j in enumerate(m[:7]))
def wt(m):return sum((i+1)*((m>>(7*i))&127) for i in range(7))
def build(d,gens,goals,pr=37):
    v=mons(d)
    loc={m:i for i,m in enumerate(v)}
    choices=[(a,h) for a,(w,t) in enumerate(gens) for h in mons(d-w)]
    choices.sort(key=lambda ac:(d-gens[ac[0]][0],-ac[0],wt(ac[1]),ac[1]))
    n=len(v)
    t=len(goals)
    keep=[]
    for i0 in range(0,len(choices),n*2):
        grp=keep+choices[i0:i0+2*n]
        k=len(grp)
        A=fl.nmod_mat(n,k+t,pr)
        for j,(a,h) in enumerate(grp):
            for m,c in gens[a][1]:
                A[loc[m+h],j]=c
        for j,(_,row) in enumerate(goals):
            for m,c in row:
                A[loc[m],k+j]=c
        R,rk=A.rref()
        del A
        keep=[]
        where=[]
        pos=0
        for i in range(rk):
            while not R[i,pos]:pos+=1
            if pos>=k:break
            keep.append(grp[pos])
            where.append(pos)
        if rk==len(keep):
            sol=[]
            for j in range(t):
                coef=[(a,h,int(R[i,k+j])) for i,(a,h) in enumerate(keep) if R[i,k+j]]
                check={}
                for a,h,x in coef:
                    for m,c in gens[a][1]:
                        check[h+m]=(check.get(h+m,0)+x*c)%pr
                assert {z:c for z,c in check.items() if c}==dict(goals[j][1])
                sol.append(coef)
            return sol
        del R
    raise ValueError((d,len(choices),len(keep),t))
def prove(drops):
    t0=time.time()
    gens=[]
    for f in edge():
        q=[(pack(m),int(c)) for m,c in f.terms()]
        gens.append((max(wt(m) for m,c in q),q))
    order=[]
    for key,group in groupby(enumerate(drops),key=lambda a:(a[1][0],0 if a[1][0]>16 else a[0])):
        d=key[0]
        goals=[(w,row) for _,(_,w,row) in group]
        sols=build(d,gens,goals)
        order.extend([(d,w,sol) for (w,row),sol in zip(goals,sols)])
        gens+=goals
        print(d,len(goals),sum(map(len,sols)),round(time.time()-t0,2),flush=True)
    used=set([len(order)+7])
    for i in range(len(gens)-1,7,-1):
        if i in used:
            used.update(a for a,h,x in order[i-8][2])
    print('used',len(used),sum(len(z) for j,(_,_,z) in enumerate(order,8) if j in used))
    keep=sorted(set(range(8))|used)
    return [(d,w,[(keep.index(a),h,x) for a,h,x in z]) for j,(d,w,z) in enumerate(order,8) if j in used]

def encode_certificate(order):
    # Each block is an earlier polynomial index followed by coefficients
    # of all monomials in the required weight, including trailing zeroes.
    code="0123456789abcdefghijklmnopqrstuvwxyz_"
    lines=[]
    weights=[12,13,14,15,16,17,18,24]
    for i,(d,w,rows) in enumerate(order,8):
        parts=[str(i),str(d),str(w)]
        blocks={}
        for a,h,x in rows:
            assert a<i and 0<x<37
            q=blocks.setdefault(a,{})
            assert h not in q
            q[h]=x
        for a,c in sorted(blocks.items()):
            terms=mons(d-weights[a])
            assert set(c).issubset(terms)
            parts.extend([str(a),"".join(code[c.get(m,0)] for m in terms)])
        weights.append(w)
        lines.append("\t".join(parts))
    return "\n".join(lines)+"\n"

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    from hashlib import sha256
    drops=scan(37,4,32,verbose=False)
    assert len(drops)==244 and drops[-1]==(16,0,[(0,1)])
    data=encode_certificate(prove(drops))
    print("certificate",sha256(data.encode()).hexdigest())
    target=Path(__file__).with_name("multipliers37.tsv")
    if target.exists():
        assert data==target.read_text(encoding="utf8")
    else:
        with target.open("x",encoding="utf8",newline="\n") as out:
            out.write(data)
