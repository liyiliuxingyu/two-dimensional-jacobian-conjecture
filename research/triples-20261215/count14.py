"""G193 to G202. Geometry is an input. No Q200 or Q201 deletion."""
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as Q
from io import StringIO
from pathlib import Path
import sys
from sympy import symbols, expand

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "nodes-20261215"))
with redirect_stdout(StringIO()):
    from count13 import left, prev, details
from dual13 import side, graph, projection

def bridges(a,b,M,N):
    out = []
    for n in range(1, 13):
        if n >= Q(6,M)+Q(6,N):
            continue
        slope = Q(b*n,a+b)
        d = slope.denominator
        if a*slope >= 5 or a%d == 0:
            continue
        assert (a+b)%d==0 and (a+b)//d >= 1
        out.append((n,d))
    return out

# Recompute every input from the genus-five rows and match each by its full key.
seen, result, lost = [], [], Counter()
rows = sorted(prev.coarse(5))
for k,row in enumerate(rows,1):
    p,q,h,m,H,*_ = row
    for z,s,g,K in details(5,row):
        f = tuple(c[2] for _,_,c in z)
        if K or (k,f) not in left:
            continue
        seen.append((k,f))
        assert s==1 and g==0 and all(c[:2]==(1,1) for _,_,c in z)
        N = sum(c[1] for _,_,c in z)
        assert N==len(z)
        if N>2*K+2:
            assert len(z)==3 and p*q==6
            beta = max(Q(6*c[2],sum(A)) for A,B,c in z)
            assert beta<=p+q+1
            print("G197/G198",k,f,"beta",beta,"N",N,"max",2*K+2)
            lost["G198"]+=1
        elif (k,f) == (16,(2,6)):
            lost["G194"]+=1
        elif (k,f) == (37,(6,)):
            lost["G195"]+=1
        else:
            result.append((k,f,z))
assert sorted(seen)==sorted(left) and len(set(seen))==20
assert lost=={"G194":1,"G195":1,"G198":10}
for k,f,z in result:
    print("retained",k,rows[k-1][:5],f,[(A,B) for A,B,_ in z])
    if len(z)==2:
        assert rows[k-1][:2]==(3,2)
        M,N = (sum(A) for A,_,_ in z)
        a,b=f
        out = bridges(a,b,M,N)
        print("G199",a,b,M,N,out)
        assert out=={(1,5):[(1,6),(2,3),(3,2),(4,3),(5,6)],
                     (4,2):[(1,3),(2,3)],(6,2):[(1,4)]}[f]
        if k==13:
            G=graph(1,*(side(3,2,x) for x in z))
            assert G.diagonal().tolist()[0]==[-2,-1,-2,-2,-2,-2,-2]
            assert projection(G)==0

# Q200. Rule of four disjoint sections, genus and formal square remainder.
ranks=[]
for j in range(3):
    i=6-3*j
    r=12-3*j-2*i
    rank=r+i+j-3
    if rank<4:
        continue
    ranks.append((rank,r,i,j))
    assert all(Q(88+2*c,3)<45-rank for c in range(rank))
    I=23-rank
    assert ((22-I)%2==0)==(rank==5)
    assert 1+Q(45-rank-3-rank,2)==22-rank
assert ranks==[(4,3,3,1),(5,6,0,2)]
t,T,S,E,L=symbols("t T S E L")
f=((t-T)**2-E)*((t-S)**2-L)
R=expand(f-((t-T)*(t-S)-(E+L)/2)**2)
assert R.coeff(t,1)==expand((T-S)*(L-E))
assert expand(R.subs(L,E)+E*(T-S)**2)==0
print("Q200 rank and center counts",ranks,"quartic identity checked")
assert [(k,f) for k,f,z in result]==[(1,(1,5)),(1,(4,2)),(9,(8,)),(13,(9,)),
    (13,(6,2)),(16,(9,)),(29,(5,)),(34,(6,))]
print("G202 conditional exclusions",dict(lost),"retained",len(result),
      "rows",sorted(set(k for k,_,_ in result)))
