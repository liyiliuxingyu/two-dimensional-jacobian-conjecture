"""The two distinct Laurent ends. The variables a,b,c,l,x,y correspond to
a,b,c_1,l,x_1,y_1 in G991. All coefficients are in Q(m).
"""
from flint import fmpz_mpoly_ctx, fmpz_poly

R=fmpz_mpoly_ctx.get(("m","a","b","c","l","x","y"))
one=R.gen(0)**0

class Frac:
    """Rational functions whose denominators involve only m."""
    def __init__(self,n,d=one):
        n=n*one
        assert d
        if d!=one:
            g=n.gcd(d)
            n,d=n//g,d//g
        self.n,self.d=n,d
    def __add__(self,r):
        if not isinstance(r,Frac):r=Frac(r)
        return Frac(self.n*r.d+self.d*r.n,self.d*r.d)
    __radd__=__add__
    def __neg__(self):
        return Frac(-self.n,self.d)
    def __sub__(self,r):
        return self+(-r)
    def __rsub__(self,r):
        return r+(-self)
    def __mul__(self,r):
        if not isinstance(r,Frac):r=Frac(r)
        return Frac(self.n*r.n,self.d*r.d)
    __rmul__=__mul__
    def __pow__(self,k):
        return Frac(self.n**k,self.d**k)

def inv(r):
    if not isinstance(r,Frac):r=Frac(r)
    assert r.n and all(sum(e[1:])==0 for e in r.n.monoms())
    return Frac(r.d,r.n)


def check_zero(t):
    if isinstance(t,Frac):
        assert not t.n and t.d in (one,-one),(t.n,t.d)
        return 0
    return t



def data(m,ap,am,c1,l,x,y,last=4):
    p=2*m-1
    k=2*m+3
    A=-m*inv(k*m-1)
    I=m*0+1
    O=m*0
    def L(v):return A**2*(v*(v-1)*inv(2)-v*inv(m)+(2*m+1)*inv(m*m))
    j=(1-L(2*k))*inv(2*k-6*inv(p))
    def C2(v):return L(v)+j*(v-6*inv(p))
    def get(a,i):return a[i] if 0<=i<len(a) else O
    def co(a,b,i):return sum((a[t]*b[i-t] for t in range(max(0,i-len(b)+1),min(i+1,len(a)))),O)
    def mul(a,b):return [co(a,b,i) for i in range(min(last+1,len(a)+len(b)-1))]
    def con(a,b,c,i):return sum((co(a,b,i-j)*c[j] for j in range(min(i+1,len(c)))),O)
    ends=[]
    for a1,X in ((ap,x),(am,y)):
        z=(2*m+1)*X*inv(m)
        e=((1+2*A)*a1-c1+2*l)*inv(2*k)
        g=(c1-C2(2*k-2)*a1-A*e*2*k*(2*k-1-inv(m))+2*m*z*inv(p))*inv(2*k-2*inv(p))
        ends.append(dict(a=[I],b=[-2*I],c=[I],v=[I],w=[I],e=e,g=g,z=z))
    for i in range(1,last+1):
        for h,r in zip(ends,ends[::-1]):
            a,b,c,v,w,e,g,z=h.values()
            n=2*k-2*i
            f=C2(n)
            b0=(n+2)*e*a[-1]
            c0=((A*e*(n+2)*(n+1-inv(m))+(n+2-2*inv(p))*g-2*m*z*inv(p))*a[-1]
                    +e*e*(n+4)*(n+3)*inv(2)*get(a,i-2))
            E=co(b,v,i)+con(a,v,v,i)+b0+c0+l*co(r['b'],w,i-1)+l*l*con(r['a'],w,w,i-2)
            d=-1-2*i*A+f
            t=-E*inv(d)
            if i==1:check_zero(t-(ap if h is ends[0] else am))
            a.append(t)
            b.append((-2-2*i*A)*t+b0)
            c.append(f*t+c0)
            H=2*co(a,v,i)+b[-1]-l*con(r['b'],w,w,i-1)-2*l*l*con(r['a'],mul(w,w),w,i-2)
            v.append(-H*inv(2))
            w.append(-co(v,w,i))
    for h,r in zip(ends,ends[::-1]):
        a,b,c,v,w,e,g,z=[h[i] for i in ('a','b','c','v','w','e','g','z')]
        F,J=[A,e],[j,g]
        ia=[I]
        for i in range(1,last+1):ia.append(-co(a,ia,i))
        u=mul([(k-i)*t for i,t in enumerate(a)],ia)
        h0=mul([-t*inv(2) for t in b],ia)
        gg=[i-jj for i,jj in zip(mul(c,ia),mul(h0,h0))]
        D=mul(r['b'],ia)
        h3=mul(mul(h0,h0),h0)
        H=mul(mul(F,mul(F,F)),mul(u,u))
        L1=mul(mul(F,J),u)
        Y=[]
        E=[]
        for i in range(last+1):
            R=4-2*i-2*(m-1)*k
            T=2*m*p*h3[i]-6*m*(z*get(h0,i-1)+co(h0,gg,i))-3*l*get(D,i-1)+2*(m-1)*co(u,Y,i)
            if i<3:
                Y.append(T*inv(R))
            else:
                Y.append(p*H[i]-4*L1[i]-co(F,gg,i))
                E.append(R*Y[i]-T)
        h['E']=E
    return ends

def forms(last=4):
    m,a,b,c,l,x,y=map(Frac,R.gens())
    A,B=data(m,a+b,a-b,c,l,x+y,x-y,last)
    fs=[x*x-l*l-y*y,A['c'][2]-B['c'][2]]
    for i in range(3,last+1):
        fs.extend([A['c'][i]-B['c'][i],A['E'][i-3]-B['E'][i-3],A['E'][i-3]+B['E'][i-3]])
    return fs

def reg(f):
    assert all(sum(i[1:])==0 for i in f.monoms())
    g=fmpz_poly()
    for (d,*_),v in f.to_dict().items():
        g[int(d)]=v
    return g
def report(fs):
    for n,t in enumerate(fs):
        d=reg(t.d)
        print(n, len(t.n.monoms()), t.n.degrees()[0], d.degree(),sorted((int(i),int(j)) for i,j in d.roots()),flush=True)
        assert all(a<2 for a,b in d.roots())

def check():
    if not __debug__:raise SystemExit("enable assertions")
    F=forms()
    print("index, terms, numerator degree in m, denominator degree, integer roots")
    report(F)
    m,a,b,c,l,x,y=R.gens()
    f=2*m*m+2*m-3
    g=2*m*m+3*m-1
    k=2*m+3
    v1=(m-1)*k*f*g*(2*m+1)**2
    v2=(m+1)*(2*m+1)*k*(m*m+m-1)*(2*m*m-3*m-1)*f*f*g**3
    D2=F[1].n.subs({"b":0})
    D3=F[2].n.subs({"b":0,"a":0})
    assert D2 in (-v1*a*y,v1*a*y)
    assert D3 in (-4*v2*(c-2*l)**2*y,4*v2*(c-2*l)**2*y)
    print("two specializations for equal initial coefficients verified")
    for n,t in enumerate(F):
        terms={g[1:] for g in t.n.monoms()}
        assert len({sum(g) for g in terms})==1
        assert len({(e[1]+e[5])%2 for e in terms})==1
        print(n,"degree",sum(next(iter(terms))),"monomials",len(terms))

if __name__=="__main__":check()
