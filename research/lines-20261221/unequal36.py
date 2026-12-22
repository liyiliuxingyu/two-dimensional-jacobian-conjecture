"""Exact polynomial certificate for the orbit of length two. The variable m in
the polynomial context is used here for n=c-2. No numerical root bounds.
"""
from weight36 import Frac,R,inv,split
from direct36 import bareiss,shift
from flint import fmpz_poly as Poly

def pair(last=5):
    n,y=Frac(R.gen(0)),Frac(R.gen(2))
    p=3*n
    m=(p+1)*inv(2)
    d=n+1
    L=2*d
    b=-d*inv(p+1)
    z=n*(2*n+1)*inv((p+1)**2)
    j3=-3*n*(9*n**3+22*n*n+11*n+2)*inv(2*(3*n+1)*(3*n*n+5*n-1))
    xi=-(6*n**3+9*n*n-5*n-2)*inv((3*n+1)*(3*n*n+5*n-1))
    I=Frac(1)
    O=Frac(0)
    def D0(v):return v*(v+1)
    def D1(v):return 2*v*(v+L-1)+(L-2)*(L-1)*inv(m)+2*(v+(L-2)*inv(p))*y
    def D2(v):return (v-d)*(v-xi)
    def get(A,i):return A[i] if 0<=i<len(A) else O
    def coef(A,B,i):
        return sum((A[j]*B[i-j] for j in range(max(0,i+1-len(B)),min(i+1,len(A)))),O)
    def mul(A,B):
        return [coef(A,B,i) for i in range(min(last+1,len(A)+len(B)-1))]
    s=[I]
    u=[d]
    F=[I,I]
    J=[j3,y,-n]
    for i in range(1,last+1):
        v=d-i
        s.append(-inv(D2(v))*(D1(v+1)*s[-1]+D0(v+2)*get(s,i-2)))
        u.append(-i*s[i]-coef(u[1:],s,i-1))
    h=[-coef(F,u,i)+get([(2-L)*inv(2*m),(1-L)*inv(2*m)],i) for i in range(last+1)]
    h3=mul(mul(h,h),h)
    S=mul(mul(mul(F,F),F),mul(u,u))
    T=mul(mul(F,J),u)
    Y=[]
    eq=[]
    for i in range(last+1):
        A=4-i-L-2*(m-1)*d
        B=2*m*p*h3[i]-6*m*z*get(h,i-2)+2*(m-1)*coef(u,Y,i)
        if i==3:B=B-2*m*b*z*inv(m-1)
        if i<4:Y.append(inv(A)*B)
        else:
            Y.append(p*S[i]-4*T[i])
            V=A*Y[-1]-B
            out=split(V.n)
            assert all(a==c==0 and 0<=j<=i for a,j,c in out)
            den=split(V.d)[(0,0,0)]
            eq.append(([out.get((0,j,0),Poly()) for j in range(i+1)],den))
    return eq

def resultant(E):
    M=[]
    for row,den in E:
        n=9-len(row)
        for i in range(n+1):
            M.append([Poly()]*i+row+[Poly()]*(n-i))
    return bareiss(M)

def check():
    import hashlib
    from weight36 import det,shifts
    if not __debug__:raise SystemExit("enable assertions")
    E=pair()
    for i,(row,D) in enumerate(E,start=4):
        print("weight",i,"coefficient degrees",[e.degree() for e in row],
              "denominator degree",D.degree())
        assert all(a<1 for a,b in D.roots())
    res=resultant(E)
    print("degree",res.degree())
    print("signs n=1,2",int(res(1)>0),int(res(2)>0))
    assert (res.degree(),res(1)>0,res(2)>0)==(383,True,True)
    A=shift(res,3)
    assert len(A.coeffs())==384 and max(A.coeffs())<0
    print("negative coefficients of D(3+X)",len(A.coeffs()))
    print("sha256 signed lower hex, ascending powers, LF",
          hashlib.sha256("\n".join(format(int(a),"x") for a in A.coeffs()).encode()).hexdigest())
    # Reconstruct the same matrix transposed: coefficients of the nine multiples.
    T=[{} for i in range(9)]
    for i,(row,d) in enumerate(E):
        for k in range(5-i):
            for j,f in enumerate(row):T[k+j][k+5*i]=f
    bound=5*43+4*50
    assert bound==415 and res.degree()<=bound
    vals=[det(T,t) for t in range(1,bound+2)]
    assert all(res(t)==v for t,v in enumerate(vals,1))
    diffs=shifts(vals[2:])
    assert all(a<0 for a in diffs[:384]) and not any(diffs[384:])
    print("transposed integer determinant check n=1..416 OK, forward signs from 3 OK")

if __name__=="__main__":check()
