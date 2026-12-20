"""Optional independent arithmetic checks for the hand proof G133f."""
from sympy import Matrix, Rational as Q, zeros


def check(a,b,c,det=None):
    N=1+a+b+c
    M=zeros(N)
    M[0,0]=-3
    arms=[]
    i=0
    for n,q in zip((a,b,c),(6,2,2)):
        indices=[0]+list(range(i+1,i+n+1))
        for x,y in zip(indices,indices[1:]):
            M[x,y]=M[y,x]=1
            M[y,y]=-2
        i+=n
        M[i,i]=Q(1,q)-1
        arms.append((indices,q-n))
    corners=[0]+[L[-1] for L,R in arms]
    rest=sorted(set(range(N))-set(corners))
    C=M.extract(corners,corners)
    if rest:
        D=M.extract(corners,rest)
        C-=D*M.extract(rest,rest).inv()*D.T
    x,y,z=[r for L,r in arms]
    assert C.det()==-Q(x*y+x*z+y*z,24*a*b*c)
    if det is not None:
        assert C.det()==det
        return
    P=M.inv()
    assert P[0,0]<=Q(5,11)
    for h,(L,R) in enumerate(arms):
        u,w=[r for j,(K,r) in enumerate(arms) if h!=j]
        for i,k in enumerate(L):
            for j,l in enumerate(L):
                s,t=sorted((i,j))
                assert P[k,l]==Q((u*w-s*(u+w))*(R+t),u*w+R*(u+w))
                if s>0:
                    assert P[k,l]<0
        if h==0 and a==6:
            assert P[L[1],L[1]]==-1
        for p,t in [(1,1),(1,2),(2,1)]:
            v=Matrix([p,t])
            upper=2*v.dot(P.extract(L[:2],L[:2])*v)
            k1=(len(L)-2)*(1 if h==0 else 2)
            lower=4*p+(6-k1)*t-2
            assert upper<lower


if __name__=="__main__":
    for args in [(7,1,1,Q(1,168)),(1,1,3,Q(1,72)),(1,2,2,0),(6,1,2,0)]:
        check(*args)
    for a in range(1,7):
        for c in (1,2):
            if (a,c)!=(6,2):
                check(a,1,c)
    print("G133f Schur determinants, inverse entries and edge bounds checked")
