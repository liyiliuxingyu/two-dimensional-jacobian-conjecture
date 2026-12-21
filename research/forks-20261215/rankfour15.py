"""G204l-n. First row, bridge length one and rank four.
Geometry and the local double branch are inputs. All arithmetic is exact.
"""
from functools import reduce
from math import comb
from sympy import QQ, sqrt
from sympy.polys.rings import ring

K = QQ.algebraic_field(sqrt(-2), sqrt(-6))
# A, B, C denote alpha, beta, gamma and za is the initial double root.
R,k,r,w,b,d,e,f,h,i,u,v = ring("k r w b d e f h i u v", K)
s = K.from_sympy(sqrt(-2))/4
A,B,C = 5*s-K.one/2, s-K.one/2, 4*s-K.one/2
za = 3*K.from_sympy(sqrt(-6))/8
assert ((u-A)*(u-B)**3-u*(u+1)*(u-C)**2).is_ground
assert za**2 == -27*K.one/32


def pol():
    # Row j stores [z^j] of the transformed numerator in ascending u powers.
    c0,d0 = A*C,A*B
    c = -c0*(2*k+r+w)
    g = c0*(k**2+2*k*r+2*k*w+r*w)
    m = -k*c0*(k*r+k*w+2*r*w)
    o = k**2*c0*r*w
    j = (A+C)*k**3-b*k**2-f*k+d*k
    l = -d0*(2*k+r)
    n = d0*(k**2+2*k*r)
    p = -k**2*d0*r
    q = (A+B)*k**2-i*k-2*k
    P = [[R.one,-A-C,c0],[-3,0,b,c],[2,d,e,f,g],
         [0,0,-4*k,0,j,m],[0,0,0,0,2*k**2,-d*k**2,o]]
    T = [[R.one,-A-B,d0],[-2,h,i,l],[0,0,0,q,n],[0,0,0,0,2*k**2,p]]
    return P,T


P,T = pol()
for M,N,tail in [(P,4,6),(T,3,5)]:
    # I: u here denotes t, v the original affine fiber coordinate.
    phi = sum(row[-1]*v**(N-j) for j,row in enumerate(M))
    assert phi == A*(C if N==4 else B)*(v-k)**2*(v-r)*((v-w) if N==4 else 1)
    assert not sum(row[-2]*k**(N-j) for j,row in enumerate(M))
    # B: replace V by (v+k*u^2)/(1+u), so v now denotes the local equation
    # of Q in the infinity chart. Clear the unit (1+u)^N.
    lifted = sum((R.one*x)*u**a*(v+k*u**2)**(N-j)*(1+u)**j
                 for j,row in enumerate(M) for a,x in enumerate(row))
    for powers,coef in lifted.terms():
        n,m = powers[-2:]
        assert n+m>=2 and n+2*m>=4 and n+3*m>=tail


def jac():
    # J[n,j]=[u^n Z^j] of u^{-4} times the pole-cleared Jacobian.
    J = {}
    for j,X in enumerate(P):
        for m,x in enumerate(X):
            for l,Y in enumerate(T):
                for n,y in enumerate(Y):
                    for p,q,weight in [(0,0,1),(1,0,1),(2,1,-k)]:
                        z = j+l+q
                        t = m+n+p+2*z-4
                        fac = (m-3-p)*(l-2-q)-(j-3-q)*(n-2-p)
                        if t<=7 and fac:
                            J[t,z] = J.get((t,z),R.zero)+R.one*x*y*weight*fac
    return {ij:a for ij,a in sorted(J.items()) if a}


def centers():
    def first(row,t):
        return sum(R.one*x*t**(len(row)-j-1) for j,x in enumerate(row))
    ca = first(P[1],A)*(A-B)-first(T[1],A)*(A-C)
    cc = (sum(R.one*row[1]*2**(4-j) for j,row in enumerate(P))
          -sum(R.one*row[1]*2**(3-j) for j,row in enumerate(T)))
    return ca,cc


def coef(J,j,der=False):
    return sum(c*(l*za**(l-1) if der and l else (0 if der else za**l))
               for (n,l),c in J.items() if n==j)


subs = []


def simp(value):
    for x,y in subs:
        value = value.compose(x,y)
    return value


def solve(p,x):
    p = simp(p)
    cp = p.diff(x)
    assert cp.is_ground and cp
    y = (x*cp-p)/cp.LC
    assert not y.diff(x) and not p.compose(x,y)
    print("pivot",x,cp.as_expr().expand())
    subs.append((x,y))


def shift(J,x,uorder):
    # Z -> Z+x*u^uorder modulo u^8.
    Y = {}
    for (n,l),c in J.items():
        for a in range(min(l,(7-n)//uorder)+1):
            t = (n+uorder*a,l-a)
            Y[t] = Y.get(t,R.zero)+c*comb(l,a)*x**a
    return Y


J = jac()
assert min(n for n,l in J)==0 and max(l for n,l in J if not n)==2
assert J[0,2]==2*R.one and J[0,0]*16==-27*R.one
for x,p in zip([b,d,i,w],[*centers(),coef(J,0,True),coef(J,1)]):
    solve(p,x)
J = {ij:simp(val) for ij,val in J.items()}
assert not coef(J,0) and not coef(J,0,True) and not coef(J,1)
for a in range(1,4):
    J = shift(J,-coef(J,a,True)/4,a)
    assert not coef(J,a,True)
for a,x in enumerate((r,f,e),2):
    solve(coef(J,a),x)
F,G,H = [simp(coef(J,a)) for a in (5,6,7)]
for m,p in enumerate((F,G,H),5):
    assert p.degrees()==(1,0,0,0,0,0,0,m,0,0,0)
    assert len(p.terms())==2*m-1
resultants = [x.diff(k)*y-y.diff(k)*x for x,y in [(F,G),(F,H),(G,H)]]
degrees = [p.degree(h) for p in resultants]
assert degrees==[8,9,10]
g = reduce(lambda x,y:x.gcd(y),resultants)
assert g==R.one
print("G204n resultant degrees",degrees,"monic gcd",g.as_expr())
