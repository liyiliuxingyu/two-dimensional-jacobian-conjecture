"""Independent minors computed in the P,t coordinates. All residue reductions
are evaluations of fixed coefficients; the unknown complex b is NOT reduced.
"""
from itertools import combinations


def add(*terms):
    return [sum(v[j] for v in terms if j<len(v))%p for j in range(max(map(len,terms)))]

def mul(*terms):
    z=[1]
    for w in terms:
        if isinstance(w,int):w=[w]
        t=[0]*(len(z)+len(w)-1)
        for i,a in enumerate(z):
            for j,b in enumerate(w):
                t[i+j]=(t[i+j]+a*b)%p
        z=t
    return z

def der(v):return [(j*v[j])%p for j in range(1,len(v))]
def shift(k):return [0]*k+[1]
def sub(v,w):return add(v,mul(-1,w))
def div(a,b):return a*pow(b,-1,p)%p
def num(v,i):return v[i] if 0<=i<len(v) else 0
def top(root):
    assert (root*root+3)%p==0
    e=div(6314517+14545737*root,72313663744)
    assert (4628074479616*e**2-808258176*e+597051)%p==0
    g=[1,1,div(60236288*e+177957,478872),div(28274176*e+20007,319248),
       div(30908416*e+7371,1702656),e]
    g3=mul(g,g,g)
    f=[1]
    for i in range(1,9):
        f.append(div(g3[i]-num(mul(f,f),i),2))
    C=f[-1]*g[-1]%p
    assert C and not any(add(mul(3,f,der(g)),mul(-2,der(f),g),mul(C,shift(12))))
    return f,g,C
def rref_det(I):
    p0=1
    M=[r[:] for r in I]
    for i in range(len(M)):
        if M[i][i]==0:
            j=next((j for j in range(i+1,len(M)) if M[j][i]),None)
            if j is None:return 0
            M[j],M[i]=M[i],M[j]
            p0=-p0
        a=M[i][i];p0=p0*a%p
        M[i]=mul(div(1,a),M[i])
        for j in range(len(M)):
            if j!=i:
                M[j]=add(M[j],mul(-M[j][i],M[i]))
    assert all(M[i][j]==int(i==j) for i in range(len(M)) for j in range(len(M)))
    for i in range(len(I)):I[i][:]=M[i]
    return p0%p

def run(root,report=False):
    f,g,C=top(root)
    def make(v,b):
        d,B=v[8:]
        H=[0]+v[:5]+[((3*d-b)*f[8]-3*B*f[7])%p,-3*B*f[8]%p]
        K=v[5:8]+[((2*d-b)*g[5]-2*B*g[4])%p,-2*B*g[5]%p]
        Z=[1,-d%p,B]
        return H,K,Z
    def J3(v,b):
        H,K,Z=make(v,b)
        return add(mul(3,f,der(K)),mul(2,H,der(g)),mul(-1,der(f),K),mul(-2,g,der(H)),
                   mul(-C,shift(9),add(mul(4,Z),[0,b])))
    zero=[0]*10
    a=J3(zero,0)
    N=len(a)
    unit=[[int(i==j) for j in range(10)] for i in range(10)]
    cols=[sub(J3(v,0),a) for v in unit]
    cols.extend([mul(-1,a),sub(a,J3(zero,1))])
    mat=[list(t) for t in zip(*cols)]
    for ix in combinations(range(N),10):
        r=[mat[i][:] for i in ix]
        d1=rref_det(r)
        if d1:break
    if not d1:return
    def J2(b):
        v=[(row[10]+b*row[11])%p for row in r]
        H,K,Z=make(v,b)
        assert not any(J3(v,b))
        # Cancel positive powers of t in the coefficients of z and 1 at q=0.
        I=[0]*4+[(-2*num(mul(H,Z),j+3)-3*num(mul(f,Z,Z),j+6))%p for j in range(4,9)]
        L=[0]+[(-num(mul(K,Z),j+3)-num(mul(g,Z,Z),j+6))%p for j in range(1,6)]
        return add(mul(3,f,der(L)),mul(2,H,der(K)),mul(I,der(g)),mul(-1,der(H),K),
                   mul(-2,g,der(I)),mul(C,shift(6),Z,add(mul(6,Z),[0,3*b])))
    e0,e1,en=J2(0),J2(1),J2(-1)
    d0=mul(div(1,2),sub(e1,en))
    d2=add(e1,mul(-1,e0),mul(-1,d0))
    assert J2(2)==add(e0,mul(2,d0),mul(4,d2))
    col2=[add(mul(shift(i),der(g)),mul(-2,g,der(shift(i)))) for i in range(4)]
    col2.extend([d2,d0,e0])
    mat2=[[num(col,i) for col in col2] for i in range(len(e0))]
    for iy in combinations(range(len(e0)),7):
        r2=[mat2[i][:] for i in iy]
        d2val=rref_det(r2)
        if d2val:break
    if not d2val:return
    # Repeat both determinant computations by a division-free signed sum.
    for det,block,rows,n in [(d1,mat,ix,10),(d2val,mat2,iy,7)]:
        M=[block[i][:n] for i in rows]
        tab={0:1}
        for v in M:
            nxt={}
            for mask,c0 in tab.items():
                for j,cj in enumerate(v):
                    if mask&(1<<j):continue
                    k=mask|(1<<j)
                    nxt[k]=nxt.get(k,0)+c0*cj*(-1)**((mask>>(j+1)).bit_count())
            tab=nxt
        direct=tab[(1<<n)-1]
        assert direct%p==det
        print("lifted integer entries, determinant",direct,"residue",det)
    if report:
        print("modulus",p,"w",root,"f",f,"g",g,"C",C)
        print("P^3 rows",ix,"det",d1)
        for i in ix:print(*mat[i])
        print("solution d,B constant and slope",r[8][10:],r[9][10:])
        print("P^2 rows",iy,"det",d2val)
        for i in iy:print(*mat2[i])
    return ix,d1,iy,d2val

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    p=19
    for root,d1,d2 in [(4,17,10),(15,2,11)]:
        result=run(root,True)
        assert result==(tuple(range(10)),d1,tuple(range(7)),d2)
    print("PASS - nonzero minors of two fixed matrices in characteristic zero")
