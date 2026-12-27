"""Exact 3-jet test in F_1009. Does not assume a global two-chart solution."""
from itertools import product
from math import comb

P = 1009


def inv(v):
    return pow(v % P, -1, P)


def add(a, b, factor=1):
    return [(x+factor*y) % P for x, y in zip(a,b,strict=True)]


def mul(a,b):
    # 5 terms for the degree-four Jacobian or 4 terms for the inverse jet
    assert len(a) == len(b)
    return [sum(a[i]*b[j-i] for i in range(j+1)) % P for j in range(len(a))]


def scale(a,c):
    return [x*c % P for x in a]


def diff(a):
    return [j*x % P for j,x in enumerate(a) if j] + [0]


def ev(a,x):
    return sum(c*pow(x,j,P) for j,c in enumerate(a)) % P


def solve(matrix):
    m = [row[:] for row in matrix]
    for j in range(len(m)):
        k = next(k for k in range(j,len(m)) if m[k][j] % P)
        m[k],m[j] = m[j],m[k]
        m[j] = scale(m[j],inv(m[j][j]))
        for k in range(len(m)):
            if k != j:
                m[k] = add(m[k],m[j],-m[k][j])
    x = [row[-1] for row in m]
    assert all((sum(a*b for a,b in zip(row[:-1],x))-row[-1]) % P == 0
               for row in matrix)
    return x


def model(u):
    r = u*u//3-1
    p,q = 3*r+1,2*r+1
    t = p*inv(q) % P
    v = u*(u+1)*inv(2*(2*u*u-3)) % P
    B = [1,1,v,0,0]
    A = [1,t,t*(2*v+t-1)*inv(2) % P,t*(t-1)*(6*v+t-2)*inv(6) % P,0]
    assert A[3] and B[2]
    return p,q,A,B


def layers(data,second,third):
    p,q,A,B = data

    def cross(C,D,u,v):
        return add(scale(mul(diff(C),D),q-v),mul(C,diff(D)),u-p)

    delta = cross(A,B,0,0)
    assert not any(delta[:4]) and delta[4] == A[3]*B[2] % P != 0
    C,D = [A],[B]
    for j,target in enumerate([1,second,third],1):
        rhs = [0]*5
        for u in range(1,j):
            rhs = add(rhs,cross(C[u],D[j-u],u,j-u),-1)
        columns = []
        for i in range(5):
            a,b = [0]*5,[0]*5
            if i<3:
                a[i] = 1
            else:
                b[i-3] = 1
            h = add(cross(a,B,j,0),cross(A,b,0,j))
            assert h[4] == 0
            columns.append(h[:4]+[(q*a[0]-p*b[0]) % P])
        m = [list(col)+[v] for col,v in zip(zip(*columns),rhs[:4]+[target])]
        x = solve(m)
        C.append(x[:3]+[0]*2)
        D.append(x[3:]+[0]*3)
        total = [0]*5
        for i in range(j+1):
            total = add(total,cross(C[i],D[j-i],i,j-i))
        assert not any(total)
    return C,D


def series(C,r,Z,T,y):
    vals = [0]*4
    H = [0]+T[1:]
    powers = [[1,0,0,0],H,mul(H,H),mul(mul(H,H),H)]
    for j,U in enumerate(C):
        val = [0]*4
        for v in reversed(U[:4]):
            val = mul(val,Z)
            val[0] = (val[0]+v) % P
        power = [0]*4
        for k in range(4-j):
            power = add(power,powers[k],comb(r-j,k))
        term = [0]*j+mul(val,power)[:4-j]
        vals = add(vals,term,pow(y,-j,P))
        vals[j] = (vals[j]-ev(C[0],Z[0])*U[0]) % P
    return vals


def solve_jet(data,CD,x):
    p,q,A,B = data
    C,D = CD
    a,b = ev(A,x),ev(B,x)
    ap,bp = ev(diff(A),x),ev(diff(B),x)
    y = a*a*pow(b,-3,P) % P
    delta = (q*b*ap-p*a*bp) % P
    assert y and delta
    Z,T = [x,0,0,0],[1,0,0,0]
    for j in range(1,4):
        left = -series(C,p,Z,T,y)[j]
        right = -series(D,q,Z,T,y)[j]
        Z[j] = (left*q*b-right*p*a)*inv(delta) % P
        T[j] = (ap*right-bp*left)*inv(delta) % P
    assert not any(series(C,p,Z,T,y)) and not any(series(D,q,Z,T,y))
    return scale(T,y)


def directions(data,x,base,L,M):
    p,q,A,B = data
    a,b,ap,bp = [ev(poly,x) for poly in (A,B,diff(A),diff(B))]
    y = a*a*pow(b,-3,P) % P
    det = (q*b*ap-p*a*bp) % P
    for j,cd in enumerate([None,L,M],1):
        if j==1:
            U,V = base[0][j],base[1][j]
        else:
            U,V = (add(cd[k][j],base[k][j],-1) for k in range(2))
        assert (q*U[0]-p*V[0]) % P == 1
        delta0 = (ap*b*V[0]-bp*a*U[0]) % P
        assert (p*delta0 - (U[0]*det-ap*b)) % P == 0
        yield (delta0-pow(y,-j,P)*(ap*ev(V,x)-bp*ev(U,x)))*y*inv(det) % P


def data_rows(data,x,models):
    base,L,M,_ = models
    B,L1,M1,test = [solve_jet(data,CD,x) for CD in models]
    y,b,d,e = B
    l = add(L1,B,-1)
    m = add(M1,B,-1)
    assert not any(l[:2]+m[:3])
    assert test == add(add(B,l,37),m,-17)
    assert [b,l[2],m[3]] == list(directions(data,x,base,L,M))
    return [[d,l[2],0],[e,l[3],m[3]],
            [(y*e+b*d) % P,(y*l[3]+b*l[2]) % P,y*m[3] % P]]


def determinant(rows):
    (a,b,c),(d,e,f),(g,h,i) = rows
    return (a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)) % P


def run(u):
    data = model(u)
    p,q,A,B = data
    models = [layers(data,l,m) for l,m in [(0,0),(1,0),(0,1),(37,-17)]]
    xs = [x for x in range(1,100) if ev(A,x) and ev(B,x)][:23]
    rows = [data_rows(data,x,models) for x in xs]
    assert all(determinant(r)==0 for r in rows)
    hits = []
    for n in range(1,41):
        # n copies of P, one copy of Q. A witness suffices for this finite check.
        for i,j in product(range(len(xs)),repeat=2):
            if i==j:
                continue
            both = [add(r,s,n) for r,s in zip(rows[j],rows[i])]
            det = determinant(both)
            if det:
                hits.append((n,xs[i],xs[j],det))
                break
    assert len(hits)==40
    print("u,p,q",u,p,q,"points",len(xs),"jets",4*len(xs),
          "nonzero witnesses",len(hits),"ends",hits[0],hits[-1])


if __name__ == "__main__":
    for u in [6,-6,9,-9,12,-12]:
        run(u)
    print("G2389-G2392: exact truncated substitutions and coefficient tests passed")
    print("Finite modular checks on the auxiliary curve, not a realization of a Keller map.")
