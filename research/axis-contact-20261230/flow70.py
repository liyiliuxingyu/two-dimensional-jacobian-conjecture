"""Independent reconstruction by moving a quadratic via an affine vector field.

Do not call the old layer or lowering routines. Import its fraction arithmetic,
then compare complete rational functions with the saved construction at the end.
"""
from pathlib import Path
import sys
path=Path(__file__).resolve().parent.parent if __file__!="<stdin>" else Path("research")
sys.path.insert(0,str(path/"mixed-cubic-20261230"))
from six69 import F,u,b,h,w,one,zero


def combine(a,b):
    result=[zero]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            result[i+j]+=x*y
    return result


def deriv(poly):
    return [i*c for i,c in enumerate(poly) if i]


def update(P,Q,scale=one):
    R=P+[zero]*max(0,len(Q)-len(P))
    for i,v in enumerate(Q):
        R[i]+=scale*v
    return R


def reconstruct(W,limit):
    n=h+2*W+1
    theta=h/3+W
    H=1-4*b
    T=-3*H/h
    g=-n*(b-4*b*u+u**2)/(6*H)
    X=[one,u,g]
    ds=deriv(X)

    def constant(j,start):
        a=theta-F(j)/3
        row=list(start)
        while len(row)<5:
            i=n-len(row)+2
            row.append((i*row[-2]-(a-i+1)*row[-1])/(b*(2*a-i+2)))
        up=((a-n)*row[0]+b*(2*a-n+1)*row[1])/(n+1)
        return [up]+row

    def divide(j,row):
        a=theta-F(j)/3
        scale=theta if j==0 else one
        pair=[]
        for k in [0,1]:
            i=n-k
            pair.append(scale*((i+1)*row[k]+2*b*(i-2*a)*row[k+1])/(a*H))
        return constant(j+3,pair)

    base={0:constant(0,[zero,T]),1:constant(1,[b*(2*u-1),2*b-u])}
    for j in [0,1,3,4]:
        base[j+3]=divide(j,base[j])
    assert base[3][1:4]==[b,-2*b,one]

    def family(c,top):
        A=[one,one,c]
        Hs=update(combine(X,X),A,-4*b)
        # H(z) R_z = M (t R_t - 2 a R) + L R_t
        M=update([2*b*v for v in deriv(A)],combine(X,ds),-one)
        L=[v/(2*b) for v in update(combine(ds,Hs),combine(M,X))]
        results={}
        for j in base:
            if j>top:continue
            a=theta-F(j)/3
            rows=[base[j]]
            for i in range(1,top-j+1):
                new=[]
                for k in range(1,6):
                    r=n+1-k
                    f=sum(M[z]*(r-2*a)*rows[i-1-z][k] for z in range(min(i,len(M))))
                    f+=sum(L[z]*(r+1)*rows[i-1-z][k-1] for z in range(min(i,len(L))))
                    f-=sum(Hs[z]*(i-z)*rows[i-z][k] for z in range(1,min(i,len(Hs))))
                    new.append(f/(i*H))
                f=(a-n)*sum(v*(new[0] if z==0 else rows[i-z][1])
                                 for z,v in enumerate(X) if z<=i)
                f+=b*(2*a-n+1)*new[1]
                f-=(n+1)*sum(v*rows[i-z][0] for z,v in enumerate(A) if 0<z<=i)
                rows.append([f/(n+1)]+new)
            results[j]=rows
        def read(i,k,x=zero,y=zero,z=zero,s=zero):
            return sum(v*results[j][i-j][k+1]
                       for j,v in zip([0,1,3,4,6,7],[one,one,x,y,z,s]) if j<=i)
        return read

    c=W*g*T/b-family(zero,2)(2,2)
    J=family(c,limit)
    x=-J(3,2)
    assert J(2,1)==0 and J(2,0)==W*g*H/n
    assert J(3,2,x)==0 and J(2,2)==W*g*T/b
    return c,g,x,J


def run():
    c,g,x,J=reconstruct(w,5)
    import six69 as old
    assert (c,g,x)==(old.c,old.g,old.z3)
    tests=0
    for y in (zero,one):
        for i,k in [(2,0),(2,1),(2,2),(3,1),(3,2),(4,2),(4,3),(5,2),(5,3)]:
            assert J(i,k,x,y)==old.level(i,k,c,x,y)
            tests+=1
    print("All parameters through layer 5",tests,"rational identities")
    c,g,x,J=reconstruct(h,7)
    import seven69 as ref
    assert (c,g,x)==(ref.c,ref.g,ref.z3)
    tests=0
    for y,z,s in [(zero,zero,zero),(one,zero,zero),(zero,one,zero),(zero,zero,one)]:
        for i,k in [(3,1),(4,2),(4,3),(5,2),(5,3),(6,3),(6,4),(7,3),(7,4)]:
            assert J(i,k,x,y,z,s)==ref.level(i,k,c,x,y,z,s)
            tests+=1
    print("Single denominator through layer 7",tests,"rational identities")


if __name__=="__main__":
    run()
