"""The 99 normalized edges for (u,v)=(19,12), in a field of size 31^4.
Only standard Python is used. Nonzero elements are enumerated in one cycle.
"""
from array import array
from itertools import combinations
from functools import lru_cache

p=31
n0=p*p
size=p**4
period=size-1
omega=p
def digits(x):
    return tuple((x//p**j)%p for j in range(4))
def raw(a,b):
    c=[0]*7
    for j,x in enumerate(digits(a)):
        for k,y in enumerate(digits(b)):c[j+k]+=x*y
    for j in (6,5,4):
        for k,h in enumerate((1,4,11,4)):c[j-4+k]-=h*c[j]
    return sum(c[j]%p*p**j for j in range(4))
def construct():
    # h=X^4+4X^3+11X^2+4X+1. Multiply by 2+X and record every nonzero class.
    lg=array('i',[-1])*size
    ex=array('I',[0])*(period*2)
    a,b,c,d=1,0,0,0
    for i in range(period):
        x=a+p*(b+p*(c+p*d))
        assert x and lg[x]==-1
        ex[i]=ex[i+period]=x
        lg[x]=i
        a,b,c,d=(2*a-d)%p,(a+2*b-4*d)%p,(b+2*c-11*d)%p,(c-2*d)%p
    assert (a,b,c,d)==(1,0,0,0) and lg[0]==-1
    return lg,ex
lg,ex=construct()
ap=[array('H',[(j%p+k%p)%p+p*((j//p+k//p)%p) for k in range(n0)]) for j in range(n0)]
def plus(x,y):return ap[x%n0][y%n0]+n0*ap[x//n0][y//n0]
def mul(x,y):return ex[lg[x]+lg[y]] if x and y else 0
def inv(x):
    if not x:raise ZeroDivisionError()
    return ex[period-lg[x]]
def negative(x):return ex[lg[x]+period//2] if x else 0
def sub(x,y):return plus(x,negative(y))
def sc(x,a):return mul(x,a%p)
def power(x,n):
    if n==0:return 1
    if x:return ex[n*lg[x]%period]
    if n<0:raise ZeroDivisionError()
    return 0
def total(xs):
    v=0
    for x in xs:v=plus(v,x)
    return v
def canon(S):
    return min(tuple(sorted((j-h)%13 for j in S)) for h in S)
def frob(S):return canon(tuple(x*p%13 for x in S))

@lru_cache(None)
def edge(S):
    x=[power(omega,j) for j in range(13)]
    g1=negative(total(x[j] for j in S))
    assert g1
    def poly(J):
        f=[1]
        for i in J:
            z=negative(mul(x[i],inv(g1)))
            f.append(0)
            for l in range(len(f)-1,0,-1):f[l]=plus(f[l],mul(f[l-1],z))
        return tuple(f)
    f=poly([j for j in range(13) if j not in S])
    g=poly(S)
    assert len(f)==9 and len(g)==6 and g[1]==1 and f[8] and g[5]
    for i in range(14):
        terms=[(j,mul(g[j],f[i-j])) for j in range(6) if 0<=i-j<=8]
        z=total(x for j,x in terms)
        assert z==([1]+[0]*12+[mul(f[8],g[5])])[i]
        assert total(sc(x,12*(i-j)-19*j) for j,x in terms)==(z if i==13 else 0)
    return f,g

def rootpoly(a):
    out=[1]
    for z in a:
        out.append(0)
        for j in range(len(out)-1,0,-1):out[j]=sub(out[j],mul(out[j-1],z))
    return out[::-1]

def orbits():
    assert power(omega,13)==1 and omega!=1
    S={canon(s) for s in combinations(range(13),5)}
    assert len(S)==99
    out=[]
    while S:
        a=min(S)
        b=a
        L=[]
        while b not in L:
            S.remove(b)
            L.append(b)
            b=frob(b)
        assert b==a
        out.append(tuple(L))
    assert sorted(map(len,out))==[1]*3+[2]*6+[4]*21
    return sorted(out,key=lambda z:(len(z),z[0]))

def verify():
    assert lg[30]==period//2
    assert sorted(power(omega,i) for i in range(13))==sorted(set(power(omega,i) for i in range(13)))
    for i in range(0,period,3581):
        a,b=ex[i],ex[(i*17+5)%period]
        assert mul(a,b)==raw(a,b)
        assert mul(a,inv(a))==1 and mul(b,inv(b))==1
        assert total([a,b,negative(a),negative(b)])==0
    assert all((12*i-19*j)%31 for i in range(9) for j in range(6) if i+j)
    print("period",period,"generator",digits(ex[1]),"omega",digits(omega))
    seen=set();roots=[]
    for L in orbits():
        f,g=edge(L[0]);seen.add((f,g))
        for j,S in enumerate(L):
            F,G=edge(S)
            assert tuple(power(v,p**j) for v in f+g)==F+G
            seen.add((F,G))
            roots.append(G[2])
        print("orbit",len(L),"representative",*L[0],"g2",*digits(g[2]))
    assert len(seen)==len(set(roots))==99
    H=rootpoly(roots)
    assert all(x<31 for x in H)
    print("g2 polynomial low to high",*H)
    print("PASS - 1287 subsets, 99 classes, 30 Frobenius orbits")
    return H
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    verify()
