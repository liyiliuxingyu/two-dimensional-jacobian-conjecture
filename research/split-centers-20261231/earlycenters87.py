"""Check the two low coefficients, small residue values, and row counts."""
from math import gcd
from collections import Counter
from sympy import symbols, expand, cancel, Poly

x,u,c=symbols('x u c')
w = u**-2-c*u**-4
L=w*(2*u)**5/5-4*(2*u)**3/3+16*c*(2*u)
assert expand(L-128*c*u/5+64*u**3/15)==0
print("integral at w0:",expand(L))
f=x*(1-x+x**2)/(1-x)**4
t=x+1/x
assert cancel((1-x**5)/(1-x)**5 - 1 - 5*f)==0
assert cancel(f-(t-1)/(t-2)**2)==0
for L,values in ((2,{2:1}),(3,{2:2}),(4,{2:1,1:2}),(6,{0:2,2:3})):
    counts={}
    p=Poly((x**L-1),x,modulus=5).exquo(Poly(x-1,x,modulus=5))
    for a in range(5):
        q=Poly(x*(1-x+x**2)-a*(1-x)**4,x,modulus=5)
        k=p.gcd(q).degree()
        if k: counts[a]=k
    assert counts==values
    print("order",L,"value and number of nonunit roots",counts)
nums=Counter()
extra=[]
for z in range(1,201):
    for g in range(1,(5*z+2)//3+1):
        if (5*z+2)%g: continue
        for d in range(1,z+1):
            e=gcd(g,d)
            l=g//e
            if l==1: continue
            assert l%5
            cap=e*{2:1,3:2,4:2,6:3}.get(l,4)
            h=4*(z-d)+1
            rows=z if h>=2*z else min(2*z,z+h)
            if cap>z:
                assert l==3 and g==3*d and 5*z+2==3*g
                extra.append((z,g,d,cap,rows))
            assert cap<=rows
            nums["small" if l<7 else "large"]+=1
print("z=1..200:",dict(nums),"extra",len(extra),"first",extra[:3])
print("Only row counts and identities, no map construction.")
