"""Integer polynomial calculation for the two-line equations."""
from flint import fmpz_mpoly_ctx, fmpz_poly, fmpz_mat, nmod_mat
from functools import lru_cache

R=fmpz_mpoly_ctx.get(("m","x","y","z"))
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

def split(f):
    out={}
    for (a,i,j,k),v in f.to_dict().items():
        out.setdefault((int(i),int(j),int(k)),fmpz_poly())[int(a)]=int(v)
    return out

def equations(last=7):
    m,x,y,z=map(Frac,R.gens())
    p=2*m-1
    O=x*0
    I=O+1
    xi=-(2*m**3-m*m-8*m+1)*inv(2*m*(2*m*m+2*m-3))
    j3=-p*(4*m**3+7*m*m+1)*inv(4*m*(2*m*m+2*m-3))
    def D0(v):return v*((v+inv(2))*x*x+2*z)
    def D1(v):return (2*v*(v+m)+m-1)*x+2*(v+(m-1)*inv(p))*y
    def D2(v):return ((v-m-1)*(v-xi))
    def get(A,i):return A[i] if 0<=i<len(A) else O
    def coef(A,B,i):
        return sum((A[j]*B[i-j] for j in range(max(0,i+1-len(B)),min(i+1,len(A)))),O)
    def mul(A,B):
        return [coef(A,B,i) for i in range(min(last+1,len(A)+len(B)-1))]
    s=[I]
    u=[(m+1)*I]
    F=[I,x]
    J=[j3*I,y,z-p*x*x*inv(4)]
    for i in range(1,last+1):
        v=m+1-i
        s.append(-inv(D2(v))*(D1(v+1)*s[-1]+D0(v+2)*get(s,i-2)))
        u.append(-i*s[i]-coef(u[1:],s,i-1))
    h=[-coef(F,u,i)+get([(1-m)*inv(2*m)*I,-inv(2)*x],i) for i in range(last+1)]
    h3=mul(mul(h,h),h)
    S=mul(mul(mul(F,F),F),mul(u,u))
    T=mul(mul(F,J),u)
    Y=[]
    eq=[]
    for i in range(last+1):
        A=(4-i-(m+1)-2*(m-1)*(m+1))
        b=2*m*p*h3[i]-6*m*z*get(h,i-2)+2*(m-1)*coef(u,Y,i)
        if i<4:Y.append(inv(A)*b)
        else:
            Y.append(p*S[i]-4*T[i])
            V=A*Y[-1]-b
            out=split(V.n)
            assert all(a+b+2*c==i for a,b,c in out)
            den=split(V.d)[(0,0,0)]
            eq.append((i,out,den))
    return eq

@lru_cache(None)
def mons(h):
    return [(h-j-2*l,j,l) for l in range(h//2+1) for j in range(h+1-2*l)]

def rows(E,H):
    cols=mons(H)
    assert cols[0]==(H,0,0)
    M={m:i for i,m in enumerate(cols)}
    L=[]
    for d,eq,_ in E:
        for i,j,k in mons(H-d):
            L.append({M[a+i,b+j,t+k]-1:v for (a,b,t),v in eq.items()
                      if M[a+i,b+j,t+k]})
    return L,len(cols)-1

def selection(L,n):
    p=1000003
    T=nmod_mat(n,len(L),p)
    for i,r in enumerate(L):
        for j,a in r.items():
            T[j,i]=int(a(2))%p
    A,r=T.rref()
    assert r==n,(r,n)
    sol=[]
    j=0
    for i in range(n):
        while not A[i,j]:j+=1
        sol.append(j)
        j+=1
    return sol

def degree(M):
    return sum(max(v.degree() for v in R.values()) for R in M)

def det(M,t):
    K=fmpz_mat(len(M),len(M))
    for i,r in enumerate(M):
        for j,a in r.items():
            K[i,j]=a(t)
    return K.det()

def shifts(V):
    T=V[:]
    for i in range(1,len(V)):
        for j in range(len(V)-1,i-1,-1):
            T[j]-=T[j-1]
    return T

IDS=list(range(26))+list(range(28,36))+[37]
BOUND=1869
DEG=1734

def matrix():
    E=equations()
    for d,eq,r in E:
        assert set(eq)<=set(mons(d))
        print("weight, monomials, num deg, den deg",d,len(eq),
              max(f.degree() for f in eq.values()),r.degree())
        # Proof of nonvanishing on the integers using the list of rational roots.
        roots=r.roots()
        assert all(a<2 for a,_ in roots)
        print("integer denominator roots",sorted((int(a),int(b)) for a,b in roots))
    M,n=rows(E,10)
    assert (len(M),n)==(43,35)
    assert selection(M,n)==IDS
    T=[M[i] for i in IDS]
    assert degree(T)==BOUND
    print("rows",IDS,"degree bound",degree(T),flush=True)
    return T

def certificate(V):
    import hashlib
    assert len(V)==BOUND+1
    assert all(v>0 for v in V[:DEG+1])
    assert not any(V[DEG+1:])
    digest=hashlib.sha256("\n".join(format(int(d),"x") for d in V).encode("ascii")).hexdigest()
    print("D at m=8, bits",int(V[0]).bit_length())
    print("forward differences at 8: positive",DEG+1,"then zero",BOUND-DEG)
    print("sha256 signed lower hex differences separated by LF",digest)
    return digest

def small(T):
    out=[det(T,t) for t in range(2,8)]
    assert all(out)
    print("m=2..7 signs",[int(v>0)-int(v<0) for v in out],flush=True)
    return out

if __name__=="__main__":
    if not __debug__:raise SystemExit("enable assertions")
    T=matrix()
    small(T)
    V=shifts([det(T,t) for t in range(8,8+BOUND+1)])
    certificate(V)
