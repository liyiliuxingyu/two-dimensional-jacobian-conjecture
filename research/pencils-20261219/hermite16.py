"""Row 29, b=2. Eliminate by interpolation over Q(sqrt(-1),sqrt(5)).
No determinant computation and no import of the other eliminator.
"""
from math import prod
from sympy import I, sqrt, QQ, simplify
from sympy.polys.rings import ring

if not __debug__:
    raise RuntimeError("Run without -O")

K = QQ.algebraic_field(I,sqrt(5))
R,t,U,L = ring("t,U,L",K)
a,s = K.from_sympy(I),K.from_sympy(sqrt(5))
b,i,q = -a,(-9+s)/2,(-9-s)/2
B,T,p = t**2+1,t**2+9*t+19,t**2+6*t+4
assert T==(t-i)*(t-q) and (p**3-B*T**2).degree(t)==1
assert (p**3-B*T**2).diff(t)
def at(f,x):
    return f.compose(t,x)

def val(f,x):
    return at(f,x).const()

def interp(table):
    return sum(prod((t-y)/(x-y) for y in table if x!=y)*f for x,f in table.items())

g = (t-a)*(-4*val(p,b)/(3*(b-a)))
cq = 3*val(g,q)/(20*val(p,q))
c = interp({a:K.zero,b:K.one,q:cq})
ci = val(c,i)
y = (6*ci-(val(g,i)/val(p,i)+4*ci/3))/2
assert y+ci
h = (t-a)*(t-i)**2*interp({a:-2*a*L/(a-i)**2,b:K.one/((b-a)*(b-i)**2)})
k = c*c-h
assert at(k.diff(t),a)==2*a*L and not at(k,b)
Hi,Hq = (U+ci)**2,U**2+2*cq*U+at(k,q)
ep = {i: (U+ci)**3*(U-y)*(U-3*ci+y), q:Hq**2*(U-4*cq)}
power = [3,2,2,1]
def points(j):
    return {x:ep[x].coeff_wrt(U,j)/val(B,x)**power[j] for x in (i,q)}

n2 = interp(points(2))
n3 = interp({**points(3),a:2*L})
top = U**5+B*n3*U**3+B**2*n2*U**2
rem = {x: (-at(top.diff(t),x))%H for x,H in [(i,Hi),(q,Hq)]}
def recover(j,fa):
    e = power[j]
    seed = interp({**points(j),a:fa})
    corr = T*(t-a)
    return seed+corr*interp({
        x:(rem[x].coeff_wrt(U,j)-at((B**e*seed).diff(t),x))/
          (val(B,x)**e*val(corr.diff(t),x))
        for x in (i,q)
    })

n1,n0 = recover(1,L**2),recover(0,L*at(n2,a))
N = top+B**2*n1*U+B**3*n0
assert [f.degree(t) for f in (n0,n1,n2,n3)]==[4,4,1,2]
assert at(n1,a)==L**2 and at(n3,a)==2*L and at(n0,a)==L*at(n2,a)
for x,H in [(i,Hi),(q,Hq)]:
    assert at(N,x)==ep[x]
    assert not at(N.diff(t),x)%H
E = at(N.diff(t).diff(t),i).compose(U,-ci)
C = E.coeff(L)
assert C and E==L*C
assert C==(955-560*a+(-433+256*a)*s)/6
print("N_tt(i,-c(i))/L =",simplify(K.to_sympy(C)))
norm=prod((955-560*w*a+(-433+256*w*a)*e*s)/6
          for e in (1,-1) for w in (1,-1))
assert norm==K(1265625)
print("norm =",K.to_sympy(norm))
