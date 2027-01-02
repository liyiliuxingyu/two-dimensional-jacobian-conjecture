"""Row 13, ranks five and six. Direct polynomial jets over F_97.

No interpolation or old script import. Rank six uses a coordinate with fixed poles.
The degree bounds and the lift to characteristic zero are justified in the text.
"""
from sympy import GF, Matrix
from sympy.polys.rings import ring
from math import comb,prod
from itertools import combinations_with_replacement

if not __debug__:
    raise RuntimeError("Run without -O")

p=97
K=GF(p)
R,*X=ring("x0,x1,x2,x3,x4,x5,x6,x7,x8,x9,x10",K)
c=K(15)
I,H=K(4),K(2)
roots=[K(z) for z in (2,4,29,64,95)]
assert 3*c*c+4==0 and all((x**3-3*x+c)**3==(c+2)**3 for x in roots)
a=[(x-I)/(x-H) for x in roots if x not in (I,H)]
delta=[prod(x-y for y in a if y!=x) for x in a]

def lead(z):
    t,r=z*H-I,z-1
    return z*z*(t*t-r*r)/(H**2-1),z*(t**3-3*t*r*r+c*r**3)/(H**3-3*H+c)

u,k=zip(*[(f/d**2,g/d**2) for x,d in zip(a,delta) for f,g in [lead(x)]])
assert all(u+k) and all(y and y!=1 for y in a)
def denominator(z):
    return prod(z-y for y in a)
alpha,beta=lead(K(1))
ratio=alpha**2*denominator(K(1))/beta**3
assert ratio
for z0 in range(13):  # Degree at most 12.
    z=K(z0)
    A,B=lead(z)
    assert A**2*denominator(z)-ratio*B**3+ratio*z**3*(z-1)**9==0


def tensor(n,m):
    return [[R.zero for j in range(m)] for i in range(n)]

def conv(x,y,n):
    return [sum(x[j]*y[d-j] for j in range(d+1)) for d in range(n)]

def jet(t,param,N,L):
    # Coefficients of S^i w^j in the two normalized functions (0 <= i <= N).
    f,g=tensor(N+1,L+2),tensor(N+1,L+2)
    f[0][0]=f[0][1]=g[0][0]=g[0][1]=R.one
    if t==2:
        # New coordinate v given by z=(1+d S^2)v+b S. The three poles are constant.
        b,v,e,d,m=param[0],param[1:4],param[4:7],param[7],param[8:11]
        f[1][0]=g[1][0]=b
        if N>=2:
            f[2][0]=f[2][1]=g[2][0]=g[2][1]=d
        # Subtract the principal parts at original z=0 through orders 2 and 1.
        # S^3 in f and S^2 in g may differ by constants, annihilated in W.
        for i,A in enumerate(a):
            B=b/A
            for arr,U,V in [(f,u[i],v[i]),(g,k[i],R.zero)]:
                y0=R.one*U
                y1=U*e[i]+V
                y2=U*m[i]+V*e[i]
                terms=[y0,y1,y2,V*m[i],R.zero]
                for q in range(N+1):
                    for j in range(L+2):
                        arr[q][j]+=terms[q]*(delta[i]*(-1)**j/(1-A)**(j+1))
                arr[0][0]+=y0*(delta[i]/A)
                arr[1][0]+=(y1-B*y0)*(delta[i]/A)
                if N>=2 and arr is f:
                    arr[2][0]+=(y2-B*y1+B**2*y0)*(delta[i]/A)
    else:
        b,v,e=param[:3],param[3:6],param[6:9]
        assert t==1 and N<=3
        for i,A in enumerate(a):
            x,y=[(b[i]-b[j])/(A-a[j]) for j in range(3) if j!=i]
            for arr,U,V in [(f,u[i],v[i]),(g,k[i],R.zero)]:
                # Numerator U+V*S times product of the three linear factors.
                terms=[R.one*U,V,R.zero,R.zero]
                for b0 in (x,y,e[i]):
                    terms=[terms[0]]+[terms[h]+b0*terms[h-1] for h in (1,2,3)]
                for q in range(N+1):
                    for j in range(L+2):
                        for h in range(q+1):
                            val=delta[i]*(-1)**j*comb(h+j,h)/(1-A)**(j+h+1)
                            # g at S^3 must use the actual rational tail.
                            if j==0 and q<(3 if arr is f else 2):
                                val+=delta[i]*(-1)**h/A**(h+1)
                            arr[q][j]+=val*terms[q-h]*b[i]**h
    W=tensor(N+1,L+1)
    for q in range(N+1):
        for j in range(L+1):
            for r in range(q+1):
                for s in range(j+2):
                    coef=(3-r)*(j+1-s)-(2-q+r)*s
                    if coef:
                        W[q][j]+=coef*f[r][s]*g[q-r][j+1-s]
    return W

def kernel(t,n):
    N=9 if t==1 else 7
    row=jet(t,X,1,n-1)[1]
    M=Matrix([[int(f.coeff(v)) for v in X[:N]] for f in row])
    # Use an explicit invertible block and read off free columns in increasing order.
    from itertools import combinations
    piv=next(cols for cols in combinations(range(N),n) if M[:,cols].det()%p)
    free=sorted(set(range(N))-set(piv))
    P=M[:,piv].inv_mod(p)*M[:,free]
    vec=[R.zero]*N
    for j,k0 in enumerate(free):
        vec[k0]=X[j]
    for j,k0 in enumerate(piv):
        vec[k0]=-sum(int(P[j,r])*X[r] for r in range(len(free)))
    assert all(not f for f in jet(t,vec+[R.zero]*4,1,n-1)[1])
    print(t,n,"piv",piv,"det",M[:,piv].det()%p,flush=True)
    return vec

def solve(t,quarter):
    vec=kernel(t,4 if quarter else 6)
    n=(5 if t==1 else 3) if quarter else (3 if t==1 else 1)
    if t==2:
        W0,W1,W2=jet(t,vec+X[7:],2,11)
        assert W0[8].const() and not any(W0[:8]+W1[:4])
        A,J=W0[8:],W1[4:]
        eq=[x-y/K(4) for x,y in zip(conv(A,W2,4),conv(J,J,4))]
        N=Matrix([[int(f.coeff(v)) for v in X[7:]] for f in eq])
        print("quadratic det",N.det()%p)
        D=N.inv_mod(p)
        rhs=[sum(int(N[i,j])*X[7+j] for j in range(4))-eq[i] for i in range(4)]
        assert all(all(sum(h)==sum(h[:n])==2 for h in f) for f in rhs)
        vec.extend(sum(int(D[i,j])*rhs[j] for j in range(4)) for i in range(4))
    if not quarter:
        W0,W1,W2=jet(t,vec,2,8)
        assert W0[8].const() and not any(W0[:8]+W1[:6])
        if t==2:
            assert not any(W2[:4])
        eq=W2[:4]+[8*W0[8]*W2[4]-3*W1[6]**2]
        assert all(all(sum(h)==2 for h in f) for f in eq)
        return n,eq
    d=8 if t==1 else 12
    W=jet(t,vec,3 if t==1 else 4,7+d)
    A,J,K2,L=W[0][8:],W[1][4:],W[2],W[3]
    assert A[0].const() and all(not f for f in W[0][:8]+W[1][:4])
    r=[x-y/K(4) for x,y in zip(conv(A,K2,d),conv(J,J,d))]
    U=conv(J,r,d)
    for i,f in enumerate(conv(conv(A,A,d-4),L,d-4)):
        U[4+i]-=2*f
    assert all(all(sum(h)==2 for h in f) for f in r[:4])
    assert all(all(sum(h)==3 for h in f) for f in U[4:8])
    if t==1:
        return n,r[:4]+U[4:8]
    assert not any(r[:4])
    v=[x-y for x,y in zip(conv(J,U,d),conv(r,r,d))]
    for i,f in enumerate(conv(conv(A,A,4),conv(A,W[4],4),4)):
        v[8+i]+=4*f
    assert all(all(sum(h)==4 for h in f) for f in v[8:12])
    return n,U[4:8]+v[8:12]


def rank(n,eq):
    from sympy.polys.matrices import DomainMatrix
    def mon(d):
        return [prod([R.one]+list(v)) for v in combinations_with_replacement(X[:n],d)]
    for D in range(3,8):
        basis=mon(D)
        rows=[]
        for f in eq:
            if not f: continue
            deg=sum(f.LM)
            assert all(sum(k)==sum(k[:n])==deg for k in f)
            if deg<=D:
                for m in mon(D-deg):
                    y=m*f
                    rows.append([y.coeff(v) for v in basis])
        if not rows:
            continue
        M=DomainMatrix.from_list(rows,K)
        ids=M.transpose().rref()[1]
        r=len(ids)
        print("level",D,len(rows),len(basis),r,flush=True)
        if r==len(basis):
            val=M.extract(list(ids),list(range(r))).det()
            assert val
            print("nonzero minor",int(val),"rows",','.join(map(str,ids)))
            return D,len(rows),r
    raise ArithmeticError("No full column rank certificate at the tested degrees")


if __name__=='__main__':
    result={(1,True):(4,80,70), (1,False):(3,15,10),
            (2,True):(6,64,28), (2,False):(3,1,1)}
    for t in (1,2):
        for q in (True,False):
            print("rank",4+t,"quarter" if q else "slope >= 1/2")
            assert rank(*solve(t,q))==result[t,q]
