"""G133d-e. Alternate checks of G121h-p. Integer lattice and exact polynomial arithmetic."""
from itertools import combinations, product
from math import gcd
import sympy as sp

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")


def partitions(d,m,room,low=()):
    # Enumerate weighted contact rows by subtracting them from the prescribed totals.
    if not any(d):
        yield ()
        return
    for i in range(len(d)-1):
        for x in range(1,d[i]+1):
            for y in range(int(i==0),d[i+1]+1):
                v=tuple(x*(l==i)+y*(l==i+1) for l in range(len(d)))
                for s in range(1,min(m-4,room-1)+1):
                    item=(x+y,i,y,s)
                    rest=tuple(r-s*q for r,q in zip(d,v))
                    if item>=low and min(rest)>=0:
                        for tail in partitions(rest,m,room-1-s,item):
                            yield ((item,v),)+tail


def candidates(m,A,n):
    B=m-A
    N=n+1
    L=sp.zeros(N)
    for l in range(n):
        L[l,l+1]=L[l+1,l]=1
        L[l,l]-=1
        L[l+1,l+1]-=1
    L[0,0]+=sp.Rational(A,6)
    L[n,n]+=sp.Rational(B,6)
    P=L.inv()
    cap=int(sp.ceiling(P[n,n]))-1
    for interior in product(*[range(1,min(A*l,(B-1)*(n-l))+1) for l in range(1,n)]):
        H=sp.Matrix([0,*interior,0])
        totals=tuple(map(int,sp.Matrix([A]+[0]*(n-1)+[B-1])-L*H))
        if min(totals)<0:
            continue
        assert sum(totals)==m-1
        for axes in partitions(totals,m,m-1):
            sig,vec=zip(*axes)
            J,place,y,s=zip(*sig)
            C=list(map(int,sp.Matrix(vec)*H))
            n0=len(s)
            pairs=list(combinations(range(n0),2))
            # 12 times the contributions of delta and I after eliminating the self-intersections.
            weights=[24*t*t//(t+1) for t in s]+[
                s[i]*s[j]*(12//(1+s[i])+12//(1+s[j])) for i,j in pairs]
            choices=[]
            for d,i,b,t in sig:
                a=d-b
                if b:
                    q=gcd(a,b)
                    z=((a-1)*(b-1)+q-1)//2
                    choices.append([z] if q==1 else range(z,31))
                else:
                    choices.append([u for u in range(31) if (d!=1 or u==0)
                                        and (d!=3 or u%3!=2)])
            for i,j in pairs:
                if place[i]!=place[j] or bool(y[i])!=bool(y[j]):
                    choices.append([0])
                elif y[i]==0:
                    choices.append(range(31))
                else:
                    a,b=(J[i]-y[i])*y[j],(J[j]-y[j])*y[i]
                    choices.append([min(a,b)] if a!=b else range(a,31))
            proj=sp.Matrix(vec)*P*sp.Matrix(vec).T
            Emax=m-1-n0-sum(s)
            for c in product(*[([0] if t==1 else range(0,Emax+1,t-1)) for t in s]):
                if sum(c)>Emax:
                    continue
                fixed=sum((12//(t+1))*t*(t*(6*d-2)+ex+ci)
                          for d,t,ex,ci in zip(J,s,c,C))
                base=fixed-12*(6*m-12)
                floor=-2-n+sum(s)
                ceil=min(cap,floor+Emax-sum(c))
                if ceil<floor:
                    continue

                def walk(i,total,vs):
                    if total>12*ceil:
                        return
                    if i==len(choices):
                        if total>=12*floor and total%12==0:
                            yield total//12,vs
                    else:
                        for a in choices[i]:
                            if total+a*weights[i]>12*ceil:
                                break
                            yield from walk(i+1,total+a*weights[i],vs+(a,))

                for k,values in walk(0,base,()):
                    form=sp.zeros(n0)
                    for (i,j),val in zip(pairs,values[n0:]):
                        form[i,j]=form[j,i]=val
                    mutual=list(map(int,form*sp.Matrix(s)))
                    diag=[6*d-2+2*z-ex-ci-mi for d,z,ex,ci,mi
                          in zip(J,values,c,C,mutual)]
                    if any(a%(t+1) for a,t in zip(diag,s)):
                        continue
                    for i,t in enumerate(s):
                        form[i,i]=diag[i]//(t+1)+sp.Rational(c[i],t)
                    assert (sp.Matrix([list(s)])*form*sp.Matrix(s))[0]+sum(
                        t*q for t,q in zip(s,C))==6*m-12+k
                    # Test positive definiteness by symmetric Gaussian elimination.
                    G=proj-form
                    while G.rows and G[0,0]>0:
                        G=G[1:,1:]-G[1:,0]*G[0,1:]/G[0,0]
                    if G.rows==0:
                        yield sig,k,values,tuple(a//(t+1) for a,t in zip(diag,s))


def bridges():
    for m,A,expected in [(6,2,(0,1,0)),(7,1,(6,15,8,1,0)),
                         (7,3,(9,0)),(7,4,(4,0))]:
        for n,count in enumerate(expected,2):
            rows=list(candidates(m,A,n))
            print("G133d",m,A,n,len(rows))
            assert len(rows)==count
            for sig,k,vals,diag in rows:
                if m==6:
                    assert (sig,k)==(((5,1,4,1),),-3)
                elif A==3:
                    assert all(i==1 and not b for j,i,b,s in sig)
                    assert all(x>0 for x in vals[len(sig):])
                elif A==1:
                    assert all(i==n-1 and 6*b==j*(6-n) for j,i,b,s in sig)
                else:
                    assert all(i==0 and 3*b==2*j for j,i,b,s in sig)
                if (A==1 and n==2 and k>=-1) or A==4:
                    print(sig,k,vals,diag)

def large_pair():
    # Normalize the coefficient p6 to one; u=1/p6.
    a,d,t,b,h,k,j,l,u,x,z=sp.symbols("a d t b h k j l u x z")
    S=(d*t-a)/(1-t*t)
    diff=sp.rem(z**6+l*z**5+j*z**4+k*z**3+h*z**2+b*z,
                z**2-S*z+1/t,z).coeff(z,1) - u*t
    poly=sp.Poly(sp.cancel(t**2*(1-t**2)**5*diff), t)
    subs={}
    for i,v in enumerate([l,k,b,u]):
        eq=sp.expand(poly.nth(i).subs(subs))
        assert eq.diff(v) in (-1,1)
        subs[v]=-eq.subs({v:0})/eq.diff(v)
    rem=[sp.expand(poly.nth(i).subs(subs)) for i in range(4,9)]
    M=sp.Matrix([[e.diff(h),e.diff(j),e.subs({h:0,j:0})] for e in rem])
    assert (M*sp.Matrix([h,j,1])).expand()==sp.Matrix(rem)
    minors=[sp.expand(M[list(r),:].det()) for r in [(0,1,2),(0,1,3),(0,1,4),(0,2,3)]]
    assert minors[0].subs({d:0})==-3*a**7
    scale=[sp.Poly(sp.cancel(f.subs({a:d*x})/d**5),d) for f in minors]
    N=sp.Matrix([[p.nth(i) for i in (0,2,4)] for p in scale])
    assert (N*sp.Matrix([1,d**2,d**4])).expand()==sp.Matrix([p.as_expr() for p in scale]).expand()
    G=sp.gcd(*[sp.Poly(N[[0,1,j],:].det(),x,domain=sp.QQ) for j in (2,3)])
    assert sp.expand(G.monic().as_expr()-x**6*(x*x-1)**2)==0
    assert scale[0].as_expr().subs({x:0})==-10
    assert all(scale[0].as_expr().subs({x:t})==5*d**4 for t in (1,-1))
    print("G133e large pair univariate gcd",sp.factor(G.as_expr()))


def equal_pairs():
    s,a,z=sp.symbols("s a z")
    c=sp.symbols("c:10")
    ids=[1,2,3,5,6,7,9]
    w=z**10+sum(c[i]*z**i for i in ids)
    R=sp.rem(w,z*z-s*z+(s*s+a+1/s)/2,z).coeff(z,1)
    scaled=sp.Poly(sp.cancel(s**4*R),s)
    constraints=[scaled.nth(i) for i in range(6)]
    vars=[c[i] for i in ids if i!=6]
    det=sp.Matrix(constraints).jacobian(vars).det()
    assert det.is_Rational and det
    solved=sp.solve(constraints,vars,dict=True)
    assert len(solved)==1 and set(solved[0])==set(vars)
    val=sp.cancel(16*R.subs(solved[0])/s**2)
    even=sp.cancel((val+val.subs({s:-s}))/2)
    odd=sp.cancel((val-val.subs({s:-s}))/(2*s))
    assert sp.expand(odd+(s*s+2*a)*even)==-1
    print("G133e equal pairs Bezout",sp.expand(odd+(s*s+2*a)*even))


if __name__=="__main__":
    bridges()
    large_pair()
    equal_pairs()
