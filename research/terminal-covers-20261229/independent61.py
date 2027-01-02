"""Independent finite check for G3477. No symbolic group package or input files."""
from itertools import permutations, combinations
from math import gcd

def type_of(s):
    left=set(range(len(s)))
    result=[]
    while left:
        k=left.pop()
        length=1
        while s[k] in left:
            k=s[k]
            left.remove(k)
            length+=1
        result.append(length)
    return sorted(result)

def multiply(s,t):
    return tuple(map(s.__getitem__,t))

def transitive(x,y):
    orbit={0}
    while True:
        ext=orbit.union(map(x.__getitem__,orbit),map(y.__getitem__,orbit))
        if orbit==ext:
            return len(orbit)==len(x)
        orbit=ext

def primitive(x,y):
    n=len(x)
    for d in range(2,n):
        if n%d:
            continue
        for tail in combinations(range(1,n),d-1):
            b=frozenset((0,)+tail)
            stack=[b]
            seen={b}
            while stack:
                a=stack.pop()
                for t in (x,y):
                    block=frozenset(map(t.__getitem__,a))
                    if block not in seen:
                        seen.add(block)
                        stack.append(block)
            if len(seen)*d==n and len(set.union(*map(set,seen)))==n:
                return False
    return True

def order(x,y):
    identity=tuple(range(len(x)))
    todo=[identity]
    seen={identity}
    while todo:
        h=todo.pop()
        for t in (x,y):
            z=multiply(h,t)
            if z not in seen:
                seen.add(z)
                todo.append(z)
    return len(seen)

def check(p,q,m,h):
    n=p*q*m//h
    u=((p+q)*m-1)//h
    r=list(range(n))
    third=tuple(r[1:u]+[0]+r[u:])
    def expected(d):
        extra=n%d
        return ([extra] if extra else [])+[d]*(n//d)
    zero,pole=expected(q),expected(p)
    allx=set()
    for x in permutations(r):
        if q==2 and any(x[x[i]]!=i for i in r):
            continue
        if type_of(x)==zero and type_of(multiply(third,x))==pole and transitive(x,third):
            allx.add(x)
    x=min(allx)
    orbit=set()
    for tail in permutations(r[u:]):
        for i in range(u):
            t=tuple(r[i:u]+r[:i])+tail
            z=[-1]*n
            for j in r:
                z[t[j]]=t[x[j]]
            orbit.add(tuple(z))
    assert orbit==allx
    prim=primitive(x,third)
    size=order(x,third)
    print((p,q,m,h), "labelled",len(allx),"primitive",prim,"order",size,"representative",x)
    return size if prim else 0

if __name__=='__main__':
    rows={}
    for p in range(3,8):
        for q in range(2,p):
            if gcd(p,q)!=1:
                continue
            for m in range(1,6):
                for h in range(1,p+1):
                    if not ((q%h==0 and (p*m-1)%h==0) or (p%h==0 and (q*m-1)%h==0)):
                        continue
                    if p*q*m<8*h or (p*q-p-q)*m+1<3*h:
                        rows[p,q,m,h]=check(p,q,m,h)
    assert list(rows.values())==[0,6,12,504,720,360,24,60,120,360,120,720,5040,2520,5040]
    print("all 15 rows checked by full labelled enumeration")
