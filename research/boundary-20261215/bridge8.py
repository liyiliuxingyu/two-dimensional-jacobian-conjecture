"""G113--116: exact intersection matrices. Does not assume the projected 2x2 matrix."""
from sympy import Matrix, Rational as Q

if not __debug__:
    raise RuntimeError("Enable assertions")

# A list of arms at each vertex. Input all positive absolute weights except centers.
def boundary(centers, n, arms):
    size = n+1+sum(len(arm) for group in arms for arm in group)
    A = Matrix.zeros(size)
    A[0,0], A[n,n] = centers
    for i in range(n):
        A[i,i+1] = A[i+1,i] = 1
        if i:
            A[i,i] = -2
    j = n+1
    for h,group in enumerate(arms):
        for arm in group:
            at = h*n
            for weight in arm:
                A[j,j] = -weight
                A[j,at] = A[at,j] = 1
                j,at = j+1,j
    assert j == size
    return A


def check(label,M,pq,centers,arms,maxn,expected):
    a,b = [Q(v,pq) for v in M]
    for n in range(1,maxn+2):
        A=boundary(centers,n,arms)
        rest=[i for i in range(A.rows) if i not in [0,n]]
        C=A.extract(rest,rest)
        B=A.extract([0,n],rest)
        P=A.extract([0,n],[0,n])-B*C.inv()*B.T
        assert P==Matrix([[a-Q(1,n),Q(1,n)],[Q(1,n),b-Q(1,n)]])
        if n>maxn:
            assert P.det()>=0
            continue
        assert P.det()<0
        K=Matrix([-2-v for v in A.diagonal()])
        sq=K.dot(A.inv()*K)
        e=Matrix([a]+[0]*(n-1)+[b]+[0]*(A.rows-n-1))
        total=A.inv()*e
        assert list(total[:n+1])==[1]*(n+1)
        assert total.dot(e)==a+b
        if n<=len(expected):
            assert sq==expected[n-1]
        T=K+6*e
        if label.startswith('1'):
            assert K.dot(total)==-2
            assert (T[0],T[n])==((1,4) if label=='1a' else (2,3))
            if n<=2:
                assert 6-(2 if n==1 else 1)==int(sq+n)
                assert 1+3+9*K.dot(total)+18*(a+b)==7
        if label=='2':
            assert (T[0],T[n])==(2,3)
            assert K.dot(total)==-1
            assert 1+1-n+9*K.dot(total)+18*(a+b)==11-n
        if label=='5':
            assert 9-2-n-(5-n)==sq
        print(label,n,A.det(),sq,K.dot(total))


if __name__=="__main__":
    print("G113-114: row n determinant projected_K^2 K.B*")
    check("1a",[1,6],6,[-2,0],[[[2],[2,2]],[]],6,[Q(10,3),Q(16,5)])
    check("1b",[3,4],6,[-1,-1],[[[2]],[[2,2]]],3,[Q(17,5),Q(10,3)])
    check("2",[3,3],6,[-1,-2],[[[2]],[[2],[2],[2]]],3,[Q(2,3),0,-2])
    check("5",[4,4],12,[-1,-1],[[[3]],[[3]]],5,[2]*5)
    for K2,KB,B2,d,s,t in [(3,-2,Q(7,6),6,21,-9),(1,-1,Q(1,2),8,17,-7)]:
        assert (K2+2*d*KB+d*d*B2, K2+d*KB)==(s,t)
    C=-boundary([-2,-2],6,[[],[]])
    assert C.det()==8
    inverse=Matrix(7,7,lambda i,j: Q((1+min(i,j))*(7-max(i,j)),8))
    assert C*inverse==Matrix.eye(7)
    # After the blow-up: Gram matrix of K, H and A_1,...,A_7
    G=Matrix.zeros(9)
    G[0,1]=G[1,0]=G[1,1]=-1
    G[1,5]=G[5,1]=1
    G[2:,2:]=-C
    star=Matrix([0,1]+list(inverse[:,3]))
    K=Matrix([1]+[0]*8)
    f,D=K+2*star,K+4*star
    assert all(x.is_Integer for x in f)
    assert list(G*star)==[-1,1]+[0]*7
    assert list(G*f)==[-2,1]+[0]*7
    assert f.dot(G*f)==0 and f.dot(G*D)==2
    assert D.dot(G*D)==8 and K.dot(G*D)==-4
    print("G115-116: intersections checked, 2H* =",list(2*star)[1:],
          "f.D' =",f.dot(G*D))
