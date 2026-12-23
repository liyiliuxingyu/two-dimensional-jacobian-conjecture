"""Independent expansion of the free coordinates via Lagrange inversion over Q."""
from flint import fmpq as Q, fmpq_poly as P, fmpq_mat


def power(f,r,n):
    assert f[0]==1
    a=[Q(1)]
    for j in range(1,n+1):
        a.append(sum((((1+r)*i-j)*f[i]*a[j-i]) for i in range(1,j+1))/j)
    return P(a)


def wr(f,g):
    return f*g.derivative()-f.derivative()*g


def reverse(f,D):
    return P([f[i] for i in range(D,-1,-1)])


def audit(D,A,B,c,s,special):
    R=A+B
    n=c*R
    k=A-B
    N=n*D
    sigma=-s**(-k)/(c*k)
    top=2*D-1
    f=P([1,B]+[(-1)**j*(j+5) for j in range(2,D+1)])
    g=P([1,-A]+[2*j+7 for j in range(2,D+1)])
    if special:
        assert D>=2
        f=g=P([1])
    v=P([0,1])
    pairs=[(v,-Q(A,B)*v)]
    pairs+=[(v**j,P([])) for j in range(2,D+1)]
    pairs+=[(P([]),v**j) for j in range(2,D+1)]
    h=wr(f,g)
    i1,i2=power(f,-1,top),power(g,-1,top)
    cols=[(wr(df,g)+wr(f,dg),
           (A*df*i1+B*dg*i2)/Q(R*D)) for df,dg in pairs]
    # In the first row only the dilation column may be nonzero.
    matrix=[]
    for j in range(1,top+1):
        p=j-2*D
        Fp=power(f,Q(A*p,R*D),top)*power(g,Q(B*p,R*D),top)
        row=[sigma*Q(k,R*j)*((dh+p*h*l)*Fp)[j-1] for dh,l in cols]
        matrix.append(row)
    J=(-k*sigma/s)*fmpq_mat(matrix).det()
    r=reverse(f,D).derivative().resultant(reverse(g,D).derivative())
    expected=s**(-2*D*k-1)*Q(D**2*R**2,B*N**(2*D))*r
    assert abs(J)==abs(expected)
    if special:
        assert not J
    else:
        assert J
    print("D,A,B,g,s",D,A,B,c,s,"ramified" if special else "sign "+str(J/expected))


for D in range(1,10):
    for a,b in [(2,1),(5,2),(7,4)]:
        audit(D,a,b,3,Q(3,2),False)
    if D>1:
        audit(D,5,2,3,Q(2),True)
