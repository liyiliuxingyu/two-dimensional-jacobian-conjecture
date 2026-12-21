"""Independent reconstruction of G988-G993 using the square root of P,
the quartic double root, and a linear differential relation for the other end.
No coefficient interpolation or numeric specialization.
"""
from ends36 import R, Frac, inv, data

m,a,b,c,l,x,y=map(Frac,R.gens())
p,k=2*m-1,2*m+3
one,zero=Frac(1),Frac(0)
A=inv(inv(m)-k)
M=A*inv(m)

def get(U,i):
    return U[i] if 0<=i<len(U) else zero

def coeff(i,*args):
    if i<0:return zero
    if len(args)==1:return get(args[0],i)
    X=args[0]
    return sum((X[u]*coeff(i-u,*args[1:]) for u in range(min(i+1,len(X))) if X[u].n),zero)

def der(n,U):
    return [(n-2*i)*v for i,v in enumerate(U)]

def find(f):
    v=f(zero)
    return -v*inv(f(one)-v)

def eq(u,v):
    assert not (u-v).n

def build(d):
    S,F,J,z=d["S"],d["F"],d["J"],d["z"]
    r=len(S)
    D=der(k,S)
    D2=der(k-1,D)
    W=[M*S[i]-coeff(i,F,D) for i in range(r)]
    # The second order equation for the square root s of P.
    K=[2*A**2*inv(m)-6*J[0]*inv(p),-2*(m*z+J[1])*inv(p)]
    G=[coeff(i,F,F,D2)+2*coeff(i,J,D)+coeff(i,K,S) for i in range(r)]
    return ([coeff(i,S,S) for i in range(r)],[-2*coeff(i,W,S) for i in range(r)],
            [coeff(i,W,W)+coeff(i,S,G) for i in range(r)])

def start(t,X):
    d={"S":[one,t*inv(2)],"F":[A,zero],"J":[zero,zero],"z":(2*m+1)*X*inv(m),
       "v":[one]}
    def first(j):
        d["J"][0]=j
        return build(d)[2][0]-1
    d["J"][0]=find(first)
    def second(e):
        d["F"][1]=e
        return t+build(d)[1][1]+c-2*l
    d["F"][1]=find(second)
    def third(j):
        d["J"][1]=j
        return build(d)[2][1]-c
    d["J"][1]=find(third)
    return d

def ordinary(h,r):
    # Multiply the Laurent series by v^2 before differentiating it.
    v=h["v"]
    i=len(v)
    aa,bb,cc=build(r)
    def conditions():
        P,B,C=build(h)
        F=coeff(i,P,v,v,v,v)+coeff(i,B,v,v,v)+coeff(i,C,v,v)+l*coeff(i-1,bb,v)+l*l*get(aa,i-2)
        D=4*coeff(i,P,v,v,v)+3*coeff(i,B,v,v)+2*coeff(i,C,v)+l*get(bb,i-1)
        return F,D
    if i>1:
        h["S"].append(zero)
        def solve(s):
            h["S"][i]=s
            return conditions()[0]
        h["S"][i]=find(solve)
    v.append(-conditions()[1]*inv(2))
    for t in conditions():eq(t,zero)

def relation(h,r,ref):
    P,B,C=build(h)
    for src,name in ((P,'a'),(B,'b'),(C,'c'),(h['v'],'v')):
        for i,u in enumerate(src):assert not (u-ref[name][i]).n,(name,i)
    D=build(r)[1]
    P1=der(2*k,P)
    P2=der(2*k-1,P1)
    F=h['F']
    z=h['z']
    # Use H_* = P Q. This relation is linear in P,C,D after removing poles.
    W=[M*coeff(i,F,F,P1)*inv(2)-coeff(i,F,F,F,P2)*inv(6)
       +coeff(i,F,C)*inv(2) for i in range(5)]
    W1=der(2*k+4,W)
    Q=[]
    for i in range(5):
        rhs=2*(m+1)*M**3*P[i]*inv(3)-z*M*get(P,i-1)-M*C[i]
        rhs+=-(m+1)*M**2*coeff(i,F,P1)+z*coeff(i-1,F,P1)*inv(2)
        rhs+=W1[i]*inv(m)-l*get(D,i-1)*inv(2*m)
        def residual():
            return coeff(i,P,der(4,Q))-(m-1)*coeff(i,P1,Q)-rhs
        if i<=2:
            Q.append(zero)
            def solve(q):
                Q[i]=q
                return residual()
            Q[i]=find(solve)
            eq(residual(),zero)
        else:
            eq(6*m*residual(),coeff(i-3,P,ref["E"]))
            print("verified third order equation at weight",i)

def check():
    if not __debug__:raise SystemExit("enable assertions")
    ends=[start(a+b,x+y),start(a-b,x-y)]
    for i in range(1,5):
        for h,r in zip(ends,ends[::-1]):ordinary(h,r)
        print("quartic and its derivative vanish through weight",i,flush=True)
    pair=data(m,a+b,a-b,c,l,x+y,x-y)
    for h,r,d in zip(ends,ends[::-1],pair):relation(h,r,d)
    print("both ends checked over Q(m)[a,b,c,l,x,y]")

if __name__=="__main__":check()
