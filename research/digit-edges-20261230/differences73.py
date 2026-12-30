"""Exact rational parameter differences, differentiated equations, and the local example."""
from flint import fmpq_poly as Poly,fmpq as Q
from math import comb, factorial, gcd


def coeff(m,c,t,u):
    a=[Q(1)]
    for k in range(m):
        a.append(a[-1]*(m-k)*(u+t*k)/((k+1)*(c+k)))
    return a


def single(p,s,u,v,c,m):
    t=p**s
    a,b=(coeff(m,c,t,x) for x in (u,v))
    r=[y/x for x,y in zip(a,b)]
    f,g=map(Poly,(a,b))
    z=Poly([0,1])
    y=f
    h=Poly([])
    d=Q(1)
    w=Q(1)
    for j in range(m+1):
        assert d==r[0]
        for k in range(m-j+1):
            left=Q(1)
            for i in range(j):
                left*=(v-u-t*i)/Q(u+t*(k+i))
            assert r[k]==(b[k]/a[k])*left
        r=[x2-x1 for x1,x2 in zip(r,r[1:])]
        first=y.derivative()
        assert not (z*(1+t*z)*first.derivative()+
                    (c+j+(u+t*(1-m+2*j))*z)*first-(m-j)*(u+t*j)*y)
        h+=Q(d,factorial(j))*z**j*y
        y=first
        if j>=2:
            w*=Q(v-u-t*(j-1),u+t*(j-1))
            lam=w/factorial(j)
            assert lam.p%p==0 and lam.q%p!=0
        d*=Q(v-u-t*j,u+t*j)
    assert g==h and g.gcd(f).degree()==0
    assert f.gcd(f.derivative()).degree()==0
    return (m+1)*(m+2)//2


def main():
    if not __debug__:
        raise RuntimeError("Python assertions required")
    for p in [3,5,7,11]:
        count=pairs=0
        for s,u,v in [(1,1,1+p),(2,2,2-p),(1,1,1+p**3)]:
            for c in [Q(1,2),Q(3,2),Q(-5,2),Q(p)]:
                for m in [1,2,3,5,7,10,13,16,20,25]:
                    count+=single(p,s,u,v,c,m)
                    pairs+=1
        print("Prime",p,"pairs",pairs,"difference entries",count)
    for u in (-3,-25):
        assert Poly(coeff(2,Q(3),8,u))(Q(2,5))==0
    print("2-adic boundary, A=-3/8,-25/8 C=3 M=2 X=16/5")
    old=new=total=0
    for q in range(5,80,2):
        d=q//2
        for a in range(1,5):
            for h in range(1,41):
                p=(a*q+d)*h
                if gcd(q,p)!=1:
                    continue
                m,e=divmod((2*a+1)*h+1,2)
                for i in range(d+2,q):
                    if (p-i)%q==0:
                        continue
                    total+=1
                    if gcd(q,p-i)>1 and not (gcd(q,p-i)==3 and e and
                             m%3==2 and (i+2*h)%9==0):
                        old+=1
                        continue
                    if gcd(q,i)>1:
                        new+=1
    print("Nonintegral layers",total,"earlier gcd filter",old,"additional",new)
    print("Integer data only, no geometric existence test")


if __name__=="__main__":
    main()
