"""The septuple root for p=5, q=3. Exact elimination and three nonzero minors."""
import sympy as s

if not __debug__:
    raise RuntimeError("Enable assertions")

x,a,b,c,d=s.symbols('x a b c d')
def power(U,j,N):
    val=[s.S.One]
    for i in range(1,N+1):
        val.append(s.expand(sum(((j+1)*k-i)*U[k-1]*val[i-k] for k in range(1,min(i,len(U))+1))/i))
    return val
D=power([a,b,c,d],s.Rational(5,3),11)
eq=D[8:11]

def basis(eqs,vars):
    I=s.groebner(eqs,*vars,order="grevlex",domain=s.QQ)
    return I.fglm("lex") if I.is_zero_dimensional else I
assert list(basis([f.subs({a:0,d:1})for f in eq],(b,c)))==[1]
E=[f.subs(a,1)for f in eq]
J=basis(E,(d,c,b))
factors=s.factor_list(J[-1])[1]
assert len(factors)==2
assert factors[0]==(3*b-1,7)
J0=basis(E+[3*b-1],(d,c,b))
assert J0.reduce(d**8)[1]==0
F,n=factors[1]
assert n==1 and s.degree(F,b)==9
J1=basis(E+[F],(d,c,b))
assert len(J1)==3 and J1[0].diff(d)==1 and J1[1].diff(c)==1 and not J1[0].has(c)
C=s.expand(c-J1[1])
D0=s.expand(d-J1[0])
assert not C.has(d,c) and not D0.has(d,c)
assert s.Poly(F,b,domain=s.QQ).is_irreducible
assert not s.rem(F,J1[2],b)
print("Irreducible factor",F)
print("c =",C)
print("d =",D0)
print('specializations')
def point(z,p):
    assert s.isprime(p) and int(F.subs(b,z))%p==0
    def at(f):
        return sum(int(q.p)*pow(int(q.q),-1,p)*pow(z,i[0],p)
                   for i,q in s.Poly(f,b,domain=s.QQ).terms())%p
    assert int(s.LC(F,b))%p!=0
    return at(C),at(D0)

def bracket(U,V,i,j):
    T={}
    for a,c in U.items():
        for b,d in V.items():
            k=a+b-1
            T[k]=T.get(k,0)+c*d*((5-i)*b-(3-j)*a)
    return T

def root(H,r,k,l,p):
    # Degree shift R=21+floor(r/2). Accumulate coefficients as z^r x^i
    # where x=1/w and Q/w^21=1+...
    A={(i,21-j):a for i,T in enumerate(H) for j,a in T.items() if (i,j)!=(0,21) and i<=r}
    R={(0,0):1}
    M=7*l+k
    f=1
    ans=0
    for i in range(1,r+(M+r//2)//5+1):
        T={}
        for (a,b),u in R.items():
            for (c,d),v in A.items():
                key=a+c,b+d
                if a+c<=r and b+d<=M+(r-a-c)//2:
                    T[key]=(T.get(key,0)+u*v)%p
        f=f*(l-3*(i-1))*pow(3*i,-1,p)%p
        ans+=f*T.get((r,M),0)
        R=T
    return ans%p

def start(p,b,c,d):
    H={21:1,16:1,11:b,6:c,1:d}
    D={35:1}
    for i in range(1,8):
        D[35-5*i]=sum((8*j-3*i)*H[21-5*j]*D[35-5*(i-j)] for j in range(1,min(i,4)+1))*pow(3*i,-1,p)%p
    J={i:v%p for i,v in bracket(D,H,0,0).items() if v%p}
    assert len(J)==1 and 0 in J
    return [D],[H]

def equations(P,Q,a,b,cond,p):
    L=[]
    for r in range(a,b+1):
        J=[0]*60
        for i in range(r+1):
            for j,v in bracket(P[i],Q[r-i],i,r-i).items():
                if j<0:
                    assert v==0
                else:J[j]+=v
        L+=J
        if r==2:L.append(P[2][21])
        if r==3:L.append(Q[3][0])
        if r==5:L.append(P[5][0])
    return [z%p for z in L+cond(P,Q)]
def solve(P,Q,b,cond,p):
    a=len(P)
    A=P+[{i:0 for i in range((3*r)%5,36+r//2,5)}for r in range(a,b+1)]
    B=Q+[{i:0 for i in range((21+3*r)%5,22+r//2,5)}for r in range(a,b+1)]
    var=[(V,r,j)for V in (A,B)for r in range(a,b+1)for j in V[r]]
    L=equations(A,B,a,b,cond,p)
    M=[[]for _ in L]
    for V,r,j in var:
        V[r][j]=1
        for t,u,v in zip(M,equations(A,B,a,b,cond,p),L):
            t.append((u-v)%p)
        V[r][j]=0
    for t,y in zip(M,L):t.append(-y%p)
    which=list(range(len(M)))
    rank=0
    for i in range(len(var)):
        pivot=next((j for j in range(rank,len(M)) if M[j][i]),None)
        if pivot is None:continue
        which[rank],which[pivot]=which[pivot],which[rank]
        M[rank],M[pivot]=M[pivot],M[rank]
        inv=pow(M[rank][i],-1,p)
        M[rank]=[u*inv%p for u in M[rank]]
        for j,row in enumerate(M):
            if j!=rank and row[i]:
                M[j]=[(u-row[i]*v)%p for u,v in zip(row,M[rank])]
        rank+=1
    more=any(row[-1]for row in M[rank:])
    print("Layer",a,b,"cols",len(var),"rank",rank,"aug",rank+int(more))
    print("  rows (zero-based)",*which[:rank])
    assert rank==len(var) and not more
    if rank==len(var) and not more:
        for (V,r,j),row in zip(var,M):V[r][j]=row[-1]
        assert not any(equations(A,B,a,b,cond,p))
    return A,B

def check(p,b,c,d):
    print('start',p,b,c,d)
    P,Q=start(p,b,c,d)
    def R(r,k,l=1):
        return root(Q,r,k,l,p)
    P,Q=solve(P,Q,1,lambda A,B:[root(B,1,5,1,p)-1],p)
    P,Q=solve(P,Q,2,lambda A,B:[root(B,2,2,1,p)],p)
    L=Q[2][22]*pow(3,-1,p)%p
    print("L",L,"moments",R(0,3),R(1,3,2),R(1,5),R(2,5,2))
    frac=(R(0,3)*R(2,5,2)-R(1,3,2)*R(1,5))%p
    print("fractional obstruction",frac)
    assert frac!=0
    P,Q=solve(P,Q,3,lambda A,B:[root(B,3,2,2,p)],p)
    S,T,U=R(0,3),R(1,3,2),R(3,4)
    def cond(A,B):
        return [root(B,5,3,1,p),S*root(B,4,4,2,p)-U*T,root(B,5,2,4,p)]
    P,Q=solve(P,Q,5,cond,p)
    M=(Q[4][23]*pow(3,-1,p)-L*L)%p
    ob=(35*L**4-126*L**2*M+54*M**2)%p
    assert ob!=0
    print("M",M,"edge obstruction",ob)

for prime,u in ((101,41),(107,16),(127,19)):
    check(prime,u,*point(u,prime))
