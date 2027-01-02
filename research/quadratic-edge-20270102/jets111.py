"""Necessary six-coefficient condition when u=k,v=k-1.
Matrices are evaluated over rationals first. Reduction is only on fixed data.
"""
from fractions import Fraction as Q
import sympy as S
def powers(g,r,N):
    arr=[Q(1)]
    for m in range(1,N+1):
        arr.append(sum(((r+1)*j-m)*g[j]*arr[m-j]/m for j in range(1,min(m,len(g)-1)+1)))
    return arr
def jet(g,k):
    r=k-1
    L=2*k-3
    D=Q(1,3*k-4)
    K=r*D
    w=powers(g,Q(1,r),5)
    T=powers(g,Q(L,r),3*L+3)
    M=[]
    for i in range(6):
        C=(r*(r-1)*D**2+K**2*(2-i))*(3-i)*w[i]/2
        a=(-(r-1)*D-K*(3-i))*(4-i)*w[i-1] if i>=1 else 0
        b=(5-i)*(4-i)*w[i-2]/2 if i>=2 else 0
        c=(4-i)*w[i-1] if i>=1 else 0
        d=(Q(2,L)-(3-i))*w[i]
        e=sum((3-n-Q(2+n-i,L))*w[n]*T[3*L-2-n+i] for n in range(i+1))
        M.append([C,a,b,c,d,e])
    return M

def direct(g,k):
    # Truncated root h=q^3 g(1/q)^(1/r) in q, with direct differentiation.
    q,b,b2,c,d=S.symbols('q b b2 c d')
    r=k-1
    L=2*r-1
    D=Q(1,3*k-4)
    K=r*D
    N=3*L+3
    def conv(x,y):
        return [sum(x[j]*y[i-j] for j in range(i+1)) for i in range(N+1)]
    a=[Q(1)]+[Q(0)]*N
    g=list(map(Q,g))+[Q(0)]*(N+1-len(g))
    # Solve a^r=g successively; translation of the next coefficient is linear.
    for j in range(1,N+1):
        s=a
        for _ in range(r-1):s=conv(s,a)
        a[j]=(g[j]-s[j])/r
    assert a==powers(g,Q(1,r),N)
    u=a
    for _ in range(L-1):u=conv(u,a)
    assert u==powers(g,Q(L,r),N)
    theta=sum(a[i]*q**(3-i) for i in range(N+1))
    T=c*q**2+d*sum(u[i]*q**(3*L-i) for i in range(3*L-2))
    E=(b2-(r-1)*D*b+r*(r-1)*D**2*q/2)*theta.diff(q)
    E+=(b-K*q)**2*theta.diff(q,2)/2
    E+=(theta*T.diff(q)/L-T*theta.diff(q))/q
    coeff=S.expand(E)
    assert not any(x.as_powers_dict()[q]>3 for x in S.Add.make_args(coeff))
    rows=[]
    for i in range(6):
        f=coeff.coeff(q,3-i)
        seq=[f.subs({b:0,b2:0,c:0,d:0}),f.coeff(b,1),f.coeff(b,2),
             f.coeff(b2),f.coeff(c),f.coeff(d)]
        assert S.expand(f-sum(x*y for x,y in zip(seq,[1,b,b**2,b2,c,d])))==0
        rows.append(list(map(Q,seq)))
    return rows
def symbolic():
    k,C,p,i,a,L=S.symbols("k C p i a L")
    r=k-1
    A,D,U,M,T=S.symbols("A D U M T")
    Ap,Dp,Up,Mp=S.symbols("Ap Dp Up Mp")
    lin=k*A*Up+(k-i)*M*Dp-(r-i)*Ap*U-r*D*Mp
    T=k*A*U-r*D*M
    dT=k*(Ap*U+A*Up)-r*(Dp*M+D*Mp)
    assert S.expand(dT-(2*k-1-i)*(Ap*U-Dp*M)-lin)==0
    assert S.expand(T*Dp-r*D*(Ap*U-Dp*M)-(k*A*Dp-r*Ap*D)*U)==0
    assert S.expand(T*Ap-k*A*(Ap*U-Dp*M)-(k*A*Dp-r*Ap*D)*M)==0
    print("restoration and differential on an arbitrary homogeneous layer")
def residue(Q0,prime=19):
    Q0=Q(Q0)
    return Q0.numerator*pow(Q0.denominator,-1,prime)%prime

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    symbolic()
    for k in (3,4,5,6):
        g=[1]+[(-1)**i*(3*i+1) for i in range(1,3*k-3)]
        assert jet(g,k)==direct(g,k)
        print("two independent formulas agree for test data k =",k)
    for g,det in [([1,1,17,14,9,14],9),([1,1,10,5,14,5],8)]:
        M=jet(g,3)
        assert M==direct(g,3)
        R=S.Matrix([[residue(x) for x in row] for row in M])
        print("leading coefficients of g modulo 19",g)
        for row in R.tolist():print(*row)
        print("integer determinant",R.det(),"residue",R.det()%19)
        assert R.det()%19==det
    print("PASS - six by six obstruction for both normalized k=3 edges")
