"""Rational intersection examples for G6477--6491 and a few exact pole graphs."""
from math import gcd
from itertools import product
from sympy import Matrix, Rational, diag, eye, zeros

def cartan(arms):
    n = 1+sum(arms)
    m = 2*eye(n)
    v = 1
    for a in arms:
        last = 0
        for _ in range(a):
            m[last,v]=m[v,last]=-1
            last=v
            v+=1
    return m

def branch(label,m,beta,r):
    n=m.rows
    eps=zeros(n,1)
    inv=m.inv()
    for j in range(n):
        if 2*inv[j,j]==3 and all(z.is_Integer for z in 2*inv[:,j]):
            eps[j]=1
            break
    assert sum(eps)==1
    poles=2*inv*eps
    assert (poles.T*eps)[0]==3
    eta=-1+(eps.T*inv*eps)[0]
    N=m.det()/beta**2
    c=N*eta
    u=7-n
    assert eta==Rational(1,2) and c.is_Integer and r*c<=N
    assert u>0 or c==1
    assert u!=1 or c%2==0
    print(label,"root",j,"det",m.det(),"eta",eta,"rank",u,"c",c)
branch("A5",cartan([2,2]),1,2)
branch("D6",cartan([1,1,3]),1,2)
branch("E7",cartan([1,2,3]),1,2)
for k in (4,5,6):
    m=diag(2,cartan([1,1,k-3]))
    eps=zeros(k+1,1)
    eps[0]=eps[k]=1
    d=m.inv()*eps
    assert 2*d[0]==1 and 2*d[k]==2
    eta=-1+(eps.T*d)[0]
    assert eta==Rational(1,2)
    beta=2 if k==6 else 1
    c=eta*m.det()/beta**2
    assert c== (1 if k==6 else 4)
    print("A1+D"+str(k),"det",m.det(),"eta",eta,"rank",6-k,"c",c)
rows=0
for b in range(1,30):
    for x,y in product(range(-7,8),repeat=2):
        subgroup={(u*x+v*y)%b for u in range(b) for v in range(b)}
        assert len(subgroup)*gcd(b,x,y)==b
        rows+=1
print("cyclic quotients of meridians",rows)
rows=0
for c,z in product(range(2,101,2),range(1,501)):
    if z*z%c or 2*z%c:
        continue
    h=2*z//c
    assert z%2==0 and 4*(z*z//c)==c*h*h
    rows+=1
print("rank-one losses",rows)
print("Intersection data only. Graph realizability is not assumed.")
