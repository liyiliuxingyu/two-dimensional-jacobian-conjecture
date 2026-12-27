"""Symmetric two-value equations with the variable at infinity in even steps."""
from weight36 import Frac,R,inv,split,shifts,det,degree
from flint import nmod_mat

def pair(last=7):
    m,x,y,z=map(Frac,R.gens())
    p=2*m-1
    k=2*m+3
    I,O=Frac(1),Frac(0)
    j=-p*(m*k*(k-1)+2)*inv(2*m*(p*k-3))
    def D2(v):return v*(v-1)+2*inv(m)+2*(v-3*inv(p))*j
    def D1(v):return 2*v*(v-1)*x+2*(v-inv(p))*y-2*m*z*inv(p)
    def D0(v):return v*(v-1)*x*x
    assert not D2(k).n
    def get(A,i):return A[i] if 0<=i<len(A) else O
    def coef(A,B,i):
        return sum((A[t]*B[i-t] for t in range(max(0,i+1-len(B)),min(i+1,len(A)))),O)
    def mul(A,B):
        return [coef(A,B,i) for i in range(min(last+1,len(A)+len(B)-1))]
    s,u=[I],[k]
    F,J=[I,x],[j,y]
    for i in range(1,last+1):
        v=k-2*i
        s.append(-inv(D2(v))*(D1(v+2)*s[-1]+D0(v+4)*get(s,i-2)))
        u.append(-2*i*s[i]-coef(u[1:],s,i-1))
    h=[-coef(F,u,i)+get([inv(m)],i) for i in range(last+1)]
    h3=mul(mul(h,h),h)
    H=mul(mul(mul(F,F),F),mul(u,u))
    L=mul(mul(F,J),u)
    Y=[]
    eq=[]
    for i in range(last+1):
        A=4-2*i-2*(m-1)*k
        B=2*m*p*h3[i]-6*m*z*get(h,i-1)+2*(m-1)*coef(u,Y,i)
        if i<3:Y.append(inv(A)*B)
        else:
            Y.append(p*H[i]-4*L[i])
            V=A*Y[-1]-B
            out=split(V.n)
            assert all(a+b+c==i for a,b,c in out)
            den=split(V.d)[(0,0,0)]
            eq.append((i,out,den))
    return eq

def mons(d):
    return [(a,b,d-a-b) for a in range(d+1) for b in range(d-a+1)]

def matrix(E,d):
    C=mons(d)
    T=[]
    for j,r,den in E:
        for a,b,c in mons(d-j):
            T.append({C.index((a+x,b+y,c+z)):f for (x,y,z),f in r.items()})
    return T,C
def system(E,d=7):
    L,C=matrix(E,d)
    back=[C.index((i,0,d-i)) for i in range(5)]
    front=[i for i in range(len(C)) if i not in back]
    assert len(front)==31
    p=1000003
    A=nmod_mat(len(front),len(L),p)
    for i,r in enumerate(L):
        for j,f in r.items():
            if j in front:A[front.index(j),i]=int(f(2))%p
    H,r=A.rref()
    assert r==31
    rows=[]
    j=0
    for i in range(r):
        while not H[i,j]:j+=1
        rows.append(j)
        j+=1
    T=[{front.index(a):f for a,f in L[i].items() if a in front} for i in rows]
    return rows,T
def check():
    E=pair()
    for i,f,r in E:
        assert all(a<2 for a,b in r.roots())
        print("i, terms, max degree, denominator degree",i,len(f),max(a.degree() for a in f.values()),r.degree())
    rows,T=system(E)
    assert rows==list(range(24))+list(range(25,32))
    b=degree(T)
    assert b==1184
    print("rows",rows,"degree bound",b,flush=True)
    assert det(T,2)>0 and det(T,3)>0
    print("positive at 2 and 3")
    V=shifts([det(T,j) for j in range(4,4+b+1)])
    assert max(V[:1068])<0 and not any(V[1068:])
    print("at 4: negative through difference 1067, zero through",b)
    import hashlib
    print("sha256 signed lower hex nonzero differences with LF",
          hashlib.sha256("\n".join(format(int(a),"x") for a in V if a).encode()).hexdigest())

if __name__=="__main__":
    if not __debug__:raise SystemExit("enable assertions")
    check()
