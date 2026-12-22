"""Kernel vectors for the seven-degree symmetric system."""
from mirror36 import pair
from audit36 import Rat
from flint import fmpz_poly as Poly

def mul(A,B):
    return [sum(A[i-j]*B[j] for j in range(i+1)) for i in range(len(A))]

def value(f,X,Y,Z):
    d=len(Y)
    one=[Rat(1)]+[Rat(0)]*(d-1)
    def powers(t):
        A=[one]
        for i in range(7):A.append(mul(A[-1],t))
        return A
    a,b,c=map(powers,(X,Y,Z))
    v=[Rat(0)]*d
    for (i,j,k),h in f.items():
        for l,t in enumerate(mul(mul(a[i],b[j]),c[k])):v[l]+=Rat(h)*t
    return v

def solve(E,X,Y,Z):
    f=E[0][1]
    assert not value(f,X,Y,Z)[0].n
    for i in range(1,len(Y)):
        Y[i]=Rat(0)
        v=value(f,X,Y,Z)[i]
        Y[i]=Rat(1)
        b=value(f,X,Y,Z)[i]-v
        assert b.n
        Y[i]=-v/b
    for i,g,r in E:
        assert not any(h.n for h in value(g,X,Y,Z))
    for i,a in enumerate(Y):
        print("y",i,"degrees",a.n.degree(),a.d.degree(),"integer poles",sorted(int(j) for j,mult in a.d.roots()))
        assert all(j<2 for j,mult in a.d.roots())

def check():
    if not __debug__:raise SystemExit("enable assertions")
    E=pair()
    m=Rat(Poly([0,1]))
    p=2*m-1
    k=2*m+3
    j=-p*(m*k*(k-1)+2)/(2*m*(p*k-3))
    alpha=(p*k-2*j)/(2*m)
    assert all(a<2 for a,b in alpha.d.roots())
    O,I=Rat(0),Rat(1)
    solve(E,[O,I,O],[m/(p*k-1),O,O],[I,O,O])
    solve(E,[I,O],[j,O],[alpha,I])
    print("all five equations vanish on both truncated substitutions in Q(m)")

if __name__=="__main__":check()
