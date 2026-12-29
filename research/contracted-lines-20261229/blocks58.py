"""G3280--3288. Exact tests; no claim of geometric realization."""
from math import gcd
from itertools import product, permutations
import sympy as s

assert __debug__
r,k=s.symbols("R k",integer=True)
M=(2*r-1-2)*(3*r-2)
D=M-2-r*(1+k*(r-1))
assert s.expand(D-(r-1)*((6-k)*r-8)+4)==0
def defect(r,k):
    return (2*r-3)*(3*r-2)-2-r*(1+k*(r-1))
exceptions=[]
for k0 in range(1,6):
    for r0 in range(3,2501):
        mass=defect(r0,k0)
        if mass<0:
            continue
        assert r0>=[3,3,4,5,9][k0-1]
        assert (-mass-4)%(r0-1)==0
        if mass%(2*r0-2)==0:
            exceptions.append((r0,k0))
assert sorted(exceptions)==[(3,2),(5,1),(5,3)]
print("G3280--3281: residual identity and arithmetic exceptions",sorted(exceptions))

# Integer inequalities for aggregate support counts; no search for maps.
admitted=0
for t,m,q in product(range(1,9),range(7,43,2),range(2,24)):
    M=t*q*m
    n=1
    Z=((m-3)*t-n)//2
    for b in range(1,Z+1):
        if M%b:
            continue
        d=M//b
        if d<=1:
            continue
        # Among displacement budgets x+2*y<=2*q*Z/b, choose the
        # least number of four-cycles consistent with index >= d.
        cap=2*q*Z//b
        y=max(d-cap,0)
        if 2*y>cap:
            continue
        assert y and b*y>=q*(3*t+n)
        assert (m-9)*t>=3*n
        assert d>2*q
        assert 2*d-2>cap+cap//2
        admitted+=1
assert admitted>0
b,t,m,n,q,Z,S,I,c,g,L=s.symbols("b t m n q Z S I c g L")
# Slack terms in the unrestricted version.
J=2*I-L
expr=(S+b*L-2*q*(3*t+n)-2*b*(c+2*g-2))
rem=(4*q*Z+S-b*J)+2*q*((m-3)*t-n-2*Z)
assert s.expand(expr-rem-2*(b*I-t*q*m-b*(c+2*g-2)))==0
print("G3282--3285: slack identity and relaxed numerical profiles",admitted)

def compose(a,b):
    return tuple(a[b[i]] for i in range(len(a)))
def inverse(a):
    return tuple(a.index(i) for i in range(len(a)))
def swap(n,i,j):
    e=list(range(n))
    e[i],e[j]=e[j],e[i]
    return tuple(e)
def power(a,d):
    v=tuple(range(len(a)))
    for _ in range(d):
        v=compose(v,a)
    return v

# G3287. Test the two periods using a family of honest permutations.
tests=0
for p in range(3,18):
    for q in range(2,p):
        if gcd(p,q)>1:
            continue
        d=pow(q,-1,p)
        for l in range(2,p+1):
            if p%l:
                continue
            sigma=(0,*range(2,l+1),1)
            rho=power(sigma,d)
            tau=[swap(l+1,0,power(rho,j)[1]) for j in range(p)]
            for j in range(p):
                assert tau[(j+q)%p]==compose(compose(sigma,tau[j]),inverse(sigma))
            for letters in (tau[:q],tau[:q][::-1]):
                v=tuple(range(l+1))
                for a in letters:
                    v=compose(v,a)
                assert (v[0]==0)==(q%(l+1)==0)
                tests+=1
print("G3287--3288: periods and first return in either cyclic order",tests)

# An independent finite check of the transitive star assertion.
count=0
for n0 in range(3,8):
    for a in permutations(range(1,n0)):
        rho=(0,*a)
        for i in range(n0):
            for j in range(i+1,n0):
                edges=set()
                x,y=i,j
                while (x,y) not in edges:
                    edges.add((x,y))
                    x,y=rho[x],rho[y]
                seen={0}
                for _ in range(n0):
                    for x,y in edges:
                        if x in seen or y in seen:
                            seen.update((x,y))
                if len(seen)==n0:
                    assert i==0 and len(edges)==n0-1
                    assert all(rho[z]!=z for z in range(1,n0))
                    count+=1
assert count>0
print("G3288: connected orbits of a transposition on 3..7 points",count)
