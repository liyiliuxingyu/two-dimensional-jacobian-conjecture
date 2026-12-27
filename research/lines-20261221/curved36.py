"""The curved second component. Variables m,x,y,z in the ring stand for
n,x,y,l. The five extra columns record the other maximal minors.
"""
from weight36 import Frac,R,inv,split
from flint import fmpz_poly as Poly

def pair(last=7):
    n,y=Frac(R.gen(0)),Frac(R.gen(2))
    x,l=Frac(R.gen(1)),Frac(R.gen(3))
    p=3*n
    m=(p+1)*inv(2)
    d=n+1
    L=2*d
    b=-x*d*inv(p+1)
    z=x*x*n*(2*n+1)*inv((p+1)**2)
    j3=-3*n*(9*n**3+22*n*n+11*n+2)*inv(2*(3*n+1)*(3*n*n+5*n-1))
    xi=-(6*n**3+9*n*n-5*n-2)*inv((3*n+1)*(3*n*n+5*n-1))
    I=Frac(1)
    O=Frac(0)
    def D0(v):return v*(v+1)*x*x
    def D1(v):return (2*v*(v+L-1)+(L-2)*(L-1)*inv(m))*x+2*(v+(L-2)*inv(p))*y-2*m*l*inv(p)
    def D2(v):return (v-d)*(v-xi)
    def get(A,i):return A[i] if 0<=i<len(A) else O
    def coef(A,B,i):
        return sum((A[j]*B[i-j] for j in range(max(0,i+1-len(B)),min(i+1,len(A)))),O)
    def mul(A,B):
        return [coef(A,B,i) for i in range(min(last+1,len(A)+len(B)-1))]
    s=[I]
    u=[d]
    F=[I,x]
    J=[j3,y,-n*x*x]
    for i in range(1,last+1):
        v=d-i
        s.append(-inv(D2(v))*(D1(v+1)*s[-1]+D0(v+2)*get(s,i-2)))
        u.append(-i*s[i]-coef(u[1:],s,i-1))
    h=[-coef(F,u,i)+get([(2-L)*inv(2*m),(1-L)*x*inv(2*m)],i) for i in range(last+1)]
    h3=mul(mul(h,h),h)
    S=mul(mul(mul(F,F),F),mul(u,u))
    T=mul(mul(F,J),u)
    Y=[]
    eq=[]
    for i in range(last+1):
        A=4-i-L-2*(m-1)*d
        B=2*m*p*h3[i]-6*m*(z*get(h,i-2)+l*get(h,i-1))+2*(m-1)*coef(u,Y,i)
        if i==2:B=B-3*m*b*l*inv(m-1)
        if i==3:B=B-2*m*b*z*inv(m-1)
        if i<4:Y.append(inv(A)*B)
        else:
            Y.append(p*S[i]-4*T[i])
            V=A*Y[-1]-B
            out=split(V.n)
            assert all(a+j+c==i for a,j,c in out)
            den=split(V.d)[(0,0,0)]
            eq.append((i,out,den))
    return eq

def mons(d):
    return [(a,b,d-a-b) for a in range(d+1) for b in range(d-a+1)]

IDS=list(range(35))+list(range(36,51))

def build(E):
    C=mons(9)
    cols=[(a,b,c) for a,b,c in C if b or a>=5]+[(a,0,9-a) for a in range(5)]
    assert sorted(cols)==C and cols[49]==(9,0,0)
    T=[]
    for i,r,den in E:
        assert all(a<1 for a,mul in den.roots())
        print("equation",i,"total terms",len(r),"denominator degree",den.degree())
        for a,b,c in mons(9-i):
            T.append({cols.index((a+x,b+y,c+z)):f for (x,y,z),f in r.items()})
    assert len(T)==52
    return [T[j] for j in IDS]

def eliminate(T):
    A=[[t.get(i,Poly()) for i in range(55)] for t in T]
    sign=1
    prev=Poly([1])
    for k in range(49):
        i=next(i for i in range(k,50) if A[i][k])
        if i!=k:
            sign=-sign
            A[k],A[i]=A[i],A[k]
        pivot=A[k][k]
        for i in range(k+1,50):
            b=A[i][k]
            for j in range(k+1,55):
                num=A[i][j]*pivot-A[k][j]*b
                q,r=divmod(num,prev)
                assert not r
                A[i][j]=q
            A[i][k]=Poly()
        prev=pivot
        if k%5==0: print("eliminated column",k,"pivot degree",pivot.degree(),flush=True)
    assert not any(A[49][:49]) and not any(A[49][50:])
    print("last row supported only at x^9",flush=True)
    return sign*A[49][49]

def verify(D):
    from weight36 import shifts
    import hashlib
    sign=lambda v:int(v>0)-int(v<0)
    print("degree",D.degree(),"small signs",[sign(D(n)) for n in range(1,8)],flush=True)
    assert all(D(n) for n in range(3,7))
    V=shifts([D(n) for n in range(7,7+D.degree()+1)])
    print("positive/zero/negative",*[sum(sign(v)==s for v in V) for s in (1,0,-1)],flush=True)
    if max(V)>=0:
        for h in range(8,101):
            for j in range(len(V)-1):V[j]+=V[j+1]
            assert V[0]<0
            if max(V)<0:
                print("all negative starting at",h)
                break
    assert max(V)<0
    print("sha256 signed lower hex differences with LF",
          hashlib.sha256("\n".join(format(int(a),"x") for a in V).encode()).hexdigest())

if __name__=="__main__":
    if not __debug__:raise SystemExit("enable assertions")
    T=build(pair())
    D=eliminate(T)
    verify(D)
