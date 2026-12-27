"""Independent upper bound on row rank after removing x^9.
Evaluate at x=t,l=1,y=g(t) modulo t^5 in Q(n).
"""
from curved36 import pair
from audit36 import Rat
from flint import fmpz_poly as Poly

def value(f,g):
    # Coefficient list after substitution. g has length 5.
    z=[Rat(0)]*5
    pw=[Rat(1)]+[Rat(0)]*4
    for j in range(8):
        for (a,b,c),v in f.items():
            if b==j:
                for i in range(5-a):
                    z[i+a]+=Rat(v)*pw[i]
        pw=[sum(pw[i-k]*g[k] for k in range(i+1)) for i in range(5)]
    return z

def check():
    if not __debug__:raise SystemExit("enable assertions")
    E=pair()
    n=Rat(Poly([0,1]))
    g=[(3*n+1)/(2*n*(3*n+5))]+[Rat(0)]*4
    f=E[0][1]
    assert not value(f,g)[0].n
    for i in range(1,5):
        g[i]=Rat(0)
        z=value(f,g)[i]
        g[i]=Rat(1)
        delta=value(f,g)[i]-z
        assert delta.n
        g[i]=-z/delta
        assert not value(f,g)[i].n
    for i,t in enumerate(g):
        print("jet",i,"degrees",t.n.degree(),t.d.degree())
        print("positive integer poles",[int(a) for a,b in t.d.roots() if a>=1])
    for i,f,den in E:
        assert not any(h.n for h in value(f,g)),i
    print("all four cleared equations vanish modulo t^5 over Q(n)")

if __name__=="__main__":check()
