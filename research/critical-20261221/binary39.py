"""G1170--1175. Two Laurent ends via the ordinary quartic and just two coordinate changes.
The test uses rational polynomial arithmetic. No numerical specialization of variables.
"""
from flint import fmpq as F, fmpq_mpoly_ctx
ctx=fmpq_mpoly_ctx.get(("a","b","c","l","x","y"))
a,b,c,l,x,y=ctx.gens()
Z=a-a
O=Z+1
def cf(series,n):
    if n<0:return Z
    f=[O]+[Z]*n
    for g in series:
        f=[sum((f[i-j]*g[j] for j in range(min(i+1,len(g)))),Z) for i in range(n+1)]
    return f[n]

def diffs(m,last):
    p=2*m-1
    k=2*m+3
    A=F(-m,k*m-1)
    def LL(v):return A**2*(F(v*(v-1),2)-F(v,m)+F(2*m+1,m*m))
    J=(1-LL(2*k))/(2*k-F(6,p))
    def T(v):return LL(v)+(v-F(6,p))*J
    class Side:
        def __init__(self,g,X):
            self.a,self.b,self.c,self.v=[O],[-2*O],[O],[O]
            e=((1+2*A)*g-c+2*l)*F(1,2*k)
            z=F(2*m+1,m)*X
            v=2*k
            Y=(c-T(v-2)*g-A*e*v*(v-1-F(1,m))+F(2*m,p)*z)*(1/(v-F(2,p)))
            self.e=e
            self.W=lambda v:A*e*v*(v-1-F(1,m))+(v-F(2,p))*Y-F(2*m,p)*z
        def step(self,d,r):
            # Quartic at v(0)=1, both it and its derivative must vanish.
            n=2*k-2*d
            a,b,c,v=self.a,self.b,self.c,self.v
            b0=(n+2)*self.e*a[d-1]
            c0=self.W(n+2)*a[d-1]+(self.e**2*F((n+4)*(n+3),2)*a[d-2] if d>=2 else Z)
            value=cf([a,v,v,v,v],d)+cf([b,v,v,v],d)+cf([c,v,v],d)+l*cf([r.b,v],d-1)+l**2*cf([r.a],d-2)
            H=-1-2*d*A+T(n)
            assert H and (m != 2 or H==2*A**2*d*(d-F(35,12)))
            a.append(-(value+b0+c0)*(1/H))
            b.append((-2-2*d*A)*a[d]+b0)
            c.append(T(n)*a[d]+c0)
            slope=4*cf([a,v,v,v],d)+3*cf([b,v,v],d)+2*cf([c,v],d)+l*cf([r.b],d-1)
            v.append(-F(1,2)*slope)
            assert not (cf([a,v,v,v,v],d)+cf([b,v,v,v],d)+cf([c,v,v],d)+l*cf([r.b,v],d-1)+l**2*cf([r.a],d-2))
    U,V=Side(a+b,x+y),Side(a-b,x-y)
    # The other end only enters with a positive power of the series parameter.
    for d in range(1,last+1):
        U.step(d,V);V.step(d,U)
    assert U.a[1]==a+b and V.a[1]==a-b and U.c[1]==V.c[1]==c
    return [u-v for u,v in zip(U.c,V.c)],U.a,V.a

def plug(P,C,X,Y):
    # a,b,c,l,x,y <- a,1,C,l,X,Y. b != 0 was proved separately.
    return sum((F(v)*a**e[0]*C**e[2]*l**e[3]*X**e[4]*Y**e[5]
                for e,v in P.to_dict().items()),Z)

def test(D,other):
    # The variable x is now the root of unity.
    if other:
        cycl=sum((x**j for j in range(5)),Z)
        X,Y=(x+x**4)*l*F(1,2),(x-x**4)*l*F(1,2)
    else:
        cycl=x-1
        X,Y=l,Z
    constant=plug(D[2],Z,X,Y)
    c0=constant*F(77,218)
    R=[plug(P,c0,X,Y)%cycl for P in D[:6]]
    assert not R[2]
    assert [int(h.degrees()[0]) for h in R[3:]]==[2,3,4]
    degrees=[]
    results=[]
    for j in (4,5):
        r=R[3].resultant(R[j],'a')%cycl
        s=cycl.resultant(r,'x')
        assert s and all(sum(e)==e[3] for e in s.monoms())
        degrees.append((int(r.degrees()[3]),int(s.degrees()[3])))
        results.append(s)
    assert degrees==([(14,56),(19,76)] if other else [(6,6),(8,8)])
    assert results[0].gcd(results[1])==1
    # Repeat the final step with the univariate extended Euclidean algorithm.
    from flint import fmpq_poly
    def uni(t):
        return fmpq_poly([t.to_dict().get((0,0,0,i,0,0),0)
                           for i in range(int(t.degrees()[3])+1)])
    f,g=map(uni,results)
    h,A,B=f.xgcd(g)
    assert h==1 and A*f+B*g==1
    print("nontrivial root",other,"degrees (first, norm)",degrees,
          "Bezout degrees",A.degree(),B.degree(),"verified")

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    D,U,V=diffs(2,7)
    for j,P in enumerate(D):
        assert all(sum(e)==j for e in P.monoms())
    assert D[2]==F(205,77)*a*b-F(195,44)*(a*y+b*x)-F(218,77)*b*c+F(6385,308)*b*l
    assert D[3].subs({"a":0,"b":0})==F(19773,616)*(c-2*l)**2*y
    assert all(not t.subs({"a":0,"b":0,"c":2,"l":1})
               for t in U[1:]+V[1:])
    print("terms in degrees 2 through 7",[len(t.monoms()) for t in D[2:]])
    print("equal first coefficients checked")
    test(D,False)
    test(D,True)
