"""G204. Independent row-one lattice and resultant checks; no old script import."""
from itertools import combinations, product
from math import isqrt
from sympy import (Matrix, Poly, Rational, cancel, expand, eye, gcd,
                   linear_eq_to_matrix, resultant, symbols)


def matrix(a,n):
    # Central chain, four lines in H, three terminal curves A,B,C and Q.
    G = -2*eye(n+9)
    out = list(range(n+5,n+9))
    for i,j in ([(j,j+1) for j in range(n)] +
                [(0,n+1),(0,n+2),(n,n+3),(n,n+4)] +
                list(zip(out, [n+1,n+3,n+4,n if a==1 else 0]))):
        G[i,j]=G[j,i]=1
    H = Matrix([2]*(n+1)+[1]*4+[0]*4)
    assert G*H==Matrix([0]*(n+5)+[1,1,1,2])
    assert abs(G.det())==108-3*a*(6-a)*n
    return G,out


def semidefinite(U,b):
    # All signs of the principal minors and the rank.
    if U.rank()>b:
        return False
    return all((-U.extract(ids,ids)).det()>=0 for j in range(1,b+1)
               for ids in combinations(range(U.rows),j))


def blocks(k):
    # A,B,C,Q,Q: assign each hit to a labelled center, then forget the labels.
    result=set()
    for seq in product(range(k),repeat=5):
        if len(set(seq))<k:
            continue
        result.add(tuple(sorted(tuple(int(x==i) for x in seq[:3])+
                                (seq[3:].count(i),) for i in range(k))))
    return sorted(result)


def run(a,n):
    G,out=matrix(a,n)
    passing=[]
    for k in range(n,6):
        b=k+1-n
        for w in blocks(k):
            W=Matrix(w)
            V=Matrix.zeros(n+9,k)
            for i,x in enumerate(out):
                V[x,:]=W[:,i].T
            U=-eye(k)-V.T*G.inv()*V
            if not semidefinite(U,b):
                continue
            allclasses=G.row_join(V).col_join(V.T.row_join(-eye(k)))
            def full_square(ids):
                rows=list(range(G.rows))+[G.rows+i for i in ids]
                det=abs(allclasses.extract(rows,rows).det(method="domain-ge"))
                return isqrt(det)**2==det
            if not all(full_square(ids) for ids in combinations(range(k),b)):
                continue
            assert n<=2
            if b>4:
                continue
            m=W*Matrix([2,2,2,3])-Matrix.ones(k,1)
            d=(a*(6-a)*n-8)//2
            if k%2==0:
                s=(k-4)//2
                assert not 0<=16-d-3*s<=b-1
                if b<=3:
                    I=20-k-d
                    for p in product(*(range(0,z+1) for z in m)):
                        D=2*Matrix(p)-m
                        if sum(D):
                            continue
                        T=U.row_join(D).col_join(D.T.row_join(Matrix([[2*(s-I)]])))
                        assert not semidefinite(T,b)
            if n==2:
                assert all(sum(row[:3])<=1 for row in w)
                q=W.T*m
                assert q[0]==(4 if (a,b)==(1,3) else 1)
                assert sorted(q[1:3])==[1,4 if a==4 else 1]
                assert 19-k-d=={(1,3):14,(1,4):13,(4,3):11}[a,b]
            passing.append(b)
            print("a n b",a,n,b,"ABCQ",w,"axis hits",list(m))
    return passing


def reciprocal():
    # Verify the two evaluation identities before normalizing the denominator.
    q,a,c,S,P,j,l,r,t=symbols("q a c S P j l r t")
    E=q**2-1
    R=q*(c-a*q)
    D=(q-P)**2*E**2+(S*E-R)*(S*q*E-P*R)
    L=(R**2*(R+2*a*E)-2*q*(R+a*E)*E**2+j*R*E**2+l*E**3)
    N=Poly(expand(D*L-E**4*(r*(q-P)*E+t*(S*E-R))),q)
    for v in (-1,1):
        m=R.subs(q,v)
        assert expand(N.eval(v)-P*m**5)==0
        assert expand(v*N.diff().eval(v)-N.eval(v)-
                      m**4*((4*c*v-5*a-2*S)*P-2*v*S))==0
    h,X=symbols("h X")
    s=-Rational(5,2)
    p=-5/(4*h)
    u=q*(h-q)/E
    den=(q-p)**2+X*(s-u)*(s*q-p*u)
    beta=r*(q-p)+t*(s-u)
    Y=Poly(cancel(h**2*E**5*((X*u**2*(u+2)-2*(u+1)*q+j*u+l)*den-beta)),q)
    assert Y.degree()==12
    eq=[Y.nth(k) for k in range(3,13)]+[Y.nth(0)-Y.nth(2)]
    M,T=linear_eq_to_matrix(eq,(j,l,r,t))
    M=M.row_join(T)
    minors=[]
    for ids,mul in [([1,6,7,8,9],1),([3,6,7,8,9],1),([1,7,8,9,10],X)]:
        f=M.extract(ids,range(5)).det(method="domain-ge")
        minors.append(Poly(cancel(f/h**6/mul),X,h).as_expr())
    R1,R2=[resultant(minors[0],g,X) for g in minors[1:]]
    A=gcd(Poly(R1,h,domain='QQ'),Poly(R2,h,domain='QQ')).monic()
    print("resultant gcd", A.as_expr())
    assert A.as_expr()==h**6


for n in (1,5):
    assert (45-7*n)//2>4
for a,n,out in [(1,2,[3,4]),(1,3,[]),(1,4,[]),(4,1,[2]*3+[3]*6+[4]*2),(4,2,[3,3])]:
    assert run(a,n)==out
reciprocal()
