"""Independent coefficient and local orbit checks for G6709--6723."""
from math import gcd
import sympy as S
r,z,T,h,Y,x = S.symbols("r z T h Y x")
ncheck=0
for n in range(15):
    N=2*n+1
    f=sum(S.binomial(n,i)*z**(n-i)*r**(2*i+1)/(2*i+1) for i in range(n+1))
    assert S.expand(f.diff(r)-(z+r*r)**n)==0
    assert f.subs(z,x-r*r).expand().coeff(r,N)!=0
    # Do not assume the determinant. Pull back the form along the two maps.
    for d in [1,2,3,5,8]:
        for e in [d,-d]:
            A=T**e
            pull=S.expand(f.subs(z,A-r*r))
            assert S.expand(pull.diff(r)*A.diff(T)+2*r*pull.diff(T)
                            -e*T**(e*(n+1)-1))==0
            ncheck+=1
print("Integral kernels, leading terms and two pullback signs:",ncheck)
# Use both even and odd principal parts in the rational coordinate on Y^2=z.
for j in range(1,11):
    G=Y**(-2*j)+Y**4+3/(Y**2-2)
    u=(h+G)/(2*Y)
    assert S.cancel(2*Y*u.diff(h)-1)==0
    assert S.cancel(u.subs({h:-h-2*G,Y:-Y}, simultaneous=True)-u)==0
print("Fixed vertex: constant area and involution in 10 rational models")
# A loop changes the argument of u^{-1/N} by t/N
# and that of T by 2*t/(N*d). Count cycles on all N*d leading pairs.
count=0
for N in range(1,26,2):
    for d in range(1,20):
        M=N*d
        if M==1:
            continue
        for t in range(2,97):
            # A branch is given by j mod N, k mod M, k == 2j mod N.
            unseen={(j,2*j+N*l) for j in range(N) for l in range(d)}
            unseen={(j,k%M) for j,k in unseen}
            assert len(unseen)==M
            lens=[]
            while unseen:
                a=next(iter(unseen))
                b=a
                length=0
                while True:
                    unseen.remove(b)
                    length+=1
                    b=((b[0]+t)%N,(b[1]+2*t)%M)
                    if b==a:
                        break
                lens.append(length)
            g=gcd(M,2*t)
            assert len(lens)==g and set(lens)=={M//g}
            assert (2*t*lens[0])//M==2*t//g
            assert (lens[0]==1 and 2*t//g==1)==(2*t==M)
            count+=1
print("Orbit partitions at old axes:",count)
