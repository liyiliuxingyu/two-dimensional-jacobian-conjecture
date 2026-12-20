"""G213g-i: coefficient matrices over Q(i)[a,b], row 9.
The determinant recurrence reduces modulo the two main-line conditions.
"""
import sympy as S

t,a,b,L,h=S.symbols("t a b L h")
I=S.I
R=t*t+1
n=t*t+a*t+b
p=((3*R*n.diff(t)+R.diff(t)*n)/8).expand()
T=t*t+L*t+h
E=S.Poly(2*T*p.diff(t)+T.diff(t)*p-8*n*n,t)
sol=S.solve(E.all_coeffs()[:2],(L,h))
T=T.subs(sol).expand()
Q=[v.subs(sol).expand() for v in E.all_coeffs()[2:]]
assert len(Q)==2
print("p, T and conditions",p,T,Q)
G=S.groebner(Q,b,a,order='lex',extension=I)


def certify(M):
    size=M.rows
    assert M.cols==size
    # Accumulate minors of the first r rows by their column masks.
    d={0:S.Integer(1)}
    for row in range(size):
        dd={}
        for mask,c0 in d.items():
            for i in range(size):
                if mask>>i&1 or not M[row,i]:
                    continue
                key=mask+(1<<i)
                dd[key]=dd.get(key,0)+(-1)**((mask>>i).bit_count())*c0*M[row,i]
        d={k:G.reduce(v.expand())[1] for k,v in dd.items()}
    det=d[(1<<size)-1]
    assert list(S.groebner(Q+[det],b,a,order='lex',extension=I))==[1]
    print("size",size,"remainder",det,"basis [1]")


def first(v,m):
    f=R*T*(2*v.diff(t)*n-2*v*n.diff(t)+p.diff(t)*m-3*p*m.diff(t))
    f+=(2*T.diff(t)*R+T*R.diff(t))*p*m-2*T*R.diff(t)*v*n
    u=S.Poly(f,t)
    assert u.degree()<=8
    return [u.nth(j) for j in range(8,2,-1)]


def single(v,m):
    return first(v,m)+[(n*v-k*p*m).subs(t,x) for k,x in [(1,I),(2,-I)]]


def second(v,m):
    f=R*T*(2*v.diff(t)*n-v*n.diff(t)-3*p*m.diff(t))
    f+=3*(T.diff(t)*R+T*R.diff(t))*p*m-(T.diff(t)*R+3*T*R.diff(t))*v*n
    u=S.Poly(f,t)
    assert u.degree()<=9
    return [u.nth(j) for j in range(9,5,-1)]


def matrix(fn,deg_v,deg_m,factor=S.Integer(1)):
    z=S.Integer(0)
    return S.Matrix([fn(factor*t**i,z) for i in range(deg_v+1)] +
                    [fn(z,factor*t**i) for i in range(deg_m+1)]).T


certify(matrix(first,3,1))
certify(matrix(single,3,3))
certify(matrix(second,2,0,T*(t-I)))
