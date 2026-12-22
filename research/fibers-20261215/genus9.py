"""G118--G120. Enumerate by the two Riemann--Hurwitz numbers."""
from math import gcd
from itertools import combinations, combinations_with_replacement, product
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache

@lru_cache(None)
def parts(m,a,M):
    if a == 0:
        return ((),) if m == 0 else ()
    return tuple(t+(j,) for j in range(-(-m//a),min(M,m-a+1)+1)
                 for t in parts(m-j,a-1,j))

def orders(m,a):
    return parts(m,a,m)

def group(o,n):
    g=Counter()
    for i in o:
        g[i//gcd(i,n)]+=i
    return tuple(sorted(g.items()))

def valid(g,p,q,m,a):
    if p>4*g+2 or (p-1)*(a-2)>2*g:
        return {}
    out={}
    for v in orders(m,a):
        if g==1 and (p*v[0]>=q or len({Q(q,p*i)%1 for i in v})!=1):
            continue
        wt=group(v,q)
        if p>g+1 and (len(wt)!=1 or p*wt[0][0]>(4*g+2 if a==1 else 4*g if a==2 else 2*g+1)):
            continue
        out.setdefault(wt,[]).append(v)
    return out

def coarse(G):
    for m in range(6,(4*G+2)*(3*G-1)+1):
        for a in range(1,min(G+2,m)+1):
            for b in range(1,min(G,m)+1):
                for H in range(1+(b==1),G+2-b):
                    x=m+a+2*G-2
                    y=m+b+2*H-2
                    h=gcd(x,y)
                    p,q=x//h,y//h
                    if not 1<q<p or h<a+b-2 or p>4*G+2 or q>4*H+2:
                        continue
                    A=valid(G,p,q,m,a)
                    B=valid(H,q,p,m,b)
                    for k in A.keys() & B.keys():
                        if (p>G+1 or q>H+1) and m//k[0][0]+1<a+b:
                            continue
                        for alpha in A[k]:
                            for beta in B[k]:
                                yield p,q,h,m,H,alpha,beta


def allocations(A,B,k):
    if k==1:
        yield ((A,B),)
        return
    for i in range(1,len(A)-k+2):
        for av in set(combinations(A,i)):
            ac=tuple(sorted((Counter(A)-Counter(av)).elements()))
            for j in range(1,len(B)-k+2):
                for bv in set(combinations(B,j)):
                    if sum(av)!=sum(bv):
                        continue
                    bc=tuple(sorted((Counter(B)-Counter(bv)).elements()))
                    for r in allocations(ac,bc,k-1):
                        if (av,bv)<=r[0]:
                            yield ((av,bv),)+r

def options(p,q,A,B):
    n=sum(A)
    a,b=len(A),len(B)
    ts={v//gcd(v,q) for v in A}|{v//gcd(v,p) for v in B}
    if len(ts)!=1: return
    t=ts.pop()
    c=n//t-a-b+2
    if c<1: return
    for ns in set(combinations_with_replacement([d for d in range(1,t+1) if t%d==0],c)):
        surplus=(t-1)*(a+b-2)+sum(t-j for j in ns)
        ga=p*(a+b-2+surplus)-a+2-n
        gb=q*(a+b-2+surplus)-b+2-n
        if ga<0 or ga%2:continue
        if t>1 and ga==0 and a==1:continue
        if t==1 and (gb<0 or gb%2):continue
        yield (t,ns,surplus,ga//2,gb//2 if t==1 else None)

def refine(G,row):
    p,q,h,m,H,A,B=row
    a,b=len(A),len(B)
    d=sum(v*(p-q)//q for v in A)
    if d>2*(G-H): return
    if d==2 and H==G-1 and all((p*v//q)>(G-1)*(v*(p-q)//q) for v in A):
        return
    if G==H and 11-m-a+1>Q((2*G-2-m)**2,m) and h<=5:
        return
    for k in range(1,min(a,b,1+G//(p-1),1+H//(q-1))+1):
        for v in allocations(A,B,k):
            for u in product(*(tuple(options(p,q,av,bv)) for av,bv in v)):
                loss=h-a-b+2-sum(t[2] for t in u)
                if loss<0 or loss%2:continue
                K=loss//2
                pmins=[min(t[1]) for t in u]
                if K<sum(j-1 for j in pmins)-min(pmins)+1:continue
                yield K,tuple((av,bv)+z for (av,bv),z in zip(v,u))
def star(p,q,A,B):
    x=sum(A)
    if p!=q+1:return
    arms=[[-q//u] for u in A if u<q]+[[-2]*(p//u-1) for u in B if u<p]
    b=sum(u==q for u in A)-len(B)
    a=Q(x,p*q)
    h=b
    k=Q(-2-b)+sum(Q((-arm[0]-2),-arm[0]) for arm in arms)
    K=k*k/a-sum(Q((-arm[0]-2)**2,-arm[0]) for arm in arms)
    l=sum(map(len,arms))
    mx=-((-(K+x+l-10))//1)-1
    return b,arms,a,k,K,l,mx,x-1-mx
def double_data(p,q,v):
    a,b=[Q(sum(z[0]),p*q) for z in v]
    ss=[star(p,q,A,B) for A,B,*_ in v]
    c=sum(Q((arm[0]+2)**2,-arm[0]) for s in ss for arm in s[1])
    d,e=[s[3]+1 for s in ss]
    m=sum(sum(z[0]) for z in v)
    l=sum(s[5] for s in ss)
    for n in range(1,int(1/a+1/b)+1):
        x=Q(1,n)
        det=a*b-x*(a+b)
        if det>=0: continue
        K=((b-x)*d**2+(a-x)*e**2-2*x*d*e)/det-c
        L=10-l-n-m
        yield n,K,L,-(-(K-L)//1)-1
def rigid_reject(p,q,A,B,t,ns,extra,g,h):
    # Sufficient obstruction when only the fixed poles have nontrivial inertia.
    order=p*t
    assert all(order % j==0 for j in B)
    if not all(j==order for j in B) or not all(n==t for n in ns):
        return False
    mult=[-q//(v//t) for v in A]
    assert all(gcd(x,order)==1 for x in mult)
    return sum(pow(x,-1,order) for x in mult)%order!=0

def after_rotation(G,row):
    p,q,_,_,_,_,_=row
    return tuple((K,v) for K,v in sorted(refine(G,row))
                 if not any(rigid_reject(p,q,*z) for z in v))

def verify():
    from pathlib import Path
    import ast
    base=Path(__file__).resolve().parent
    old=base.parent/"boundary-20261215/next8.py"
    if not old.exists():
        old=Path("research/boundary-20261215/next8.py")
    tree=ast.parse(old.read_text(encoding='utf8'))
    expected,=[ast.literal_eval(st.value) for st in tree.body
               if isinstance(st,ast.Assign) and isinstance(st.targets[0],ast.Name)
               and st.targets[0].id=="EXPECTED"]
    rows=sorted(coarse(3))
    assert len(rows)==13 and rows==sorted(expected)
    print("G118: previous 13 rows reconstructed from m,a,b,H")
    rows=sorted(coarse(4))
    assert len(rows)==37
    selected=[]
    print("G119: row p q h m H alpha beta; (K, outer partition data)")
    for j,row in enumerate(rows,1):
        opts=after_rotation(4,row)
        print(j,*row)
        for K,v in opts:
            print("   ",K,v)
            assert all(z[2]==1 for z in v)
            assert K==(1 if j==2 else 0)
        if opts:
            selected.append(j)
    assert selected==[1,2,3,4,5,8,9,11,13,18,22,23,25,27,28,29,30,33,34,36]
    assert [j for j,r in enumerate(rows,1) if len(list(refine(4,r)))!=len(after_rotation(4,r))]==[7]
    print("G119 rows after allocation and cyclic tests", selected)
    single=[]
    double=[]
    print("G120: row k graph data")
    for j,row in enumerate(rows,1):
        p,q,h,m,H,A,B=row
        for K,v in after_rotation(4,row):
            assert p==q+1
            if K!=0:
                continue
            if len(v)==1:
                info=star(p,q,A,B)
                print(j,1,info)
                if info[-2]<1:
                    single.append(j)
            if len(v)==2:
                values=list(double_data(p,q,v))
                print(j,2,[sum(z[0]) for z in v],values)
                if all(x[-1]<1 for x in values):
                    double.append(j)
    assert single==[11,22,30,33] and double==[11]
    print("Forbidden U>=1: single",single,"double",double)
    for j,r,l in [(27,4,5),(34,5,8)]:
        p,q,h,m,H,A,B=rows[j-1]
        a,arms,E,KE,K,n,_,_=star(p,q,A,B)
        assert a==-1 and sorted(arms)==sorted([[-(l+1-r)],[-2]*l])
        assert n==l+1
        d=h
        D2=8-n-K+d*d/E
        KD=8-n-K+d*KE/E
        delta=1+(D2+KD)/2
        assert delta in (9,10)
        assert (l+1)*d==18
        assert (18-r+2)%r==0
        degree=(18-r+2)//r
        assert 18-(degree-1)*r==(degree-1)*(2 if j==27 else 4)
        print("G120a",j,"D2,K.D,delta,degree",D2,KD,delta,degree)

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    verify()
