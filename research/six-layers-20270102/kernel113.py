"""Check both sides of the homogeneous linearized Jacobian in all 99 fibers."""
from layers113 import (P,enc,digs,ordinary_edge,table,times,add,scalar,
                       support,omitted,invert,neg)
u,v,n,m,b=11,7,4,8,5
N=m+b
f,g=ordinary_edge(table)
f,g=list(map(enc,f)),list(map(enc,g))
A={33-4*j:x for j,x in enumerate(f)}
D={21-4*j:x for j,x in enumerate(g)}
gamma=scalar(times(f[-1],g[-1]),n)
assert times(invert(gamma),gamma)==1

def put(r,j,c):
    x=add(r.get(j,0),c)
    if x:r[j]=x
    elif j in r:del r[j]
def jac(i,U,V):
    r={}
    for h,a in A.items():
        for j,c in V.items():put(r,h+j-1,scalar(times(a,c),u*j-(v-i)*h))
    for h,a in D.items():
        for j,c in U.items():put(r,h+j-1,scalar(times(a,c),(u-i)*h-v*j))
    return r
def series(y):
    # Expand f^(y/u) using u*f*E(h)=y*E(f)*h through x^N.
    r=[1]
    for j in range(1,N+1):
        z=0
        for t in range(1,min(j,m)+1):
            z=add(z,scalar(times(r[j-t],f[t]),(y+u)*t-u*j))
        r.append(scalar(z,pow(u*j,-1,P)))
    return r

def image(L,H,K,U):
    out={}
    inv=invert(scalar(gamma,L))
    for h,z in H.items():
        for j,w in U.items():
            put(out,h+j-2,times(scalar(times(z,w),L*j-K*h),inv))
    return out
def verify(i,H):
    L=u+v-i
    U=image(L,H,u,A)
    V=image(L,H,v,D)
    assert set(U)<=set(support(u,i)) and set(V)<=set(support(v,i))
    assert not jac(i,U,V)
    aux={}
    for h,a in A.items():
        for j,c in V.items():put(aux,h+j,scalar(times(a,c),u))
    for h,a in D.items():
        for j,c in U.items():put(aux,h+j,scalar(times(a,c),-v))
    assert aux==H
    return U,V

def main():
    for i in range(1,7):
        L=u+v-i
        q,d=divmod(3*i,n)
        j0=N-q
        s=series(L)
        H={3*L-j*n:s[j] for j in range(j0) if s[j]}
        assert min(H)>2 and 3*L-j0*n==2-d
        U,V=verify(i,H)
        val=times(scalar(s[j0],-u*n*j0),invert(scalar(gamma,L)))
        assert U.get(3*u-d,0)==val
        if not d:
            verify(i,{2:1})
            assert not jac(i,D,{})
        t=series(-L)
        w={3*L-1+j*n:c for j,c in enumerate(t) if 3*L-1+j*n<=3*(u+v)-1}
        assert w[3*L-1]==1
        tests=0
        for K in (u,v):
            for h in support(K,i):
                col=jac(i,{h:1} if K==u else {},{h:1} if K==v else {})
                z=0
                for j,x in col.items():z=add(z,times(x,w.get(j,0)))
                assert not z
                tests+=1
        unit=w[omitted[i]]
        assert times(unit,invert(unit))==1
        print("level",i,"kernel",1+int(not d),"columns",tests,
              "first row",3*L-1,"selected omission",omitted[i],
              "dual0",digs(unit)[0],"Utop0",digs(val)[0])
    print("PASS - kernel, dual rows and first omitted series coefficient")
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    main()
