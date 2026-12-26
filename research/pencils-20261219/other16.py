"""G211, row 29. Check numerical consequences and two Jacobian coefficients."""
from itertools import product

import sympy as sp


def genus(d, ell, entries):
    k = d - 2 * ell
    square = d**2 // 2 + 2 * d * ell - sum(x*x for x in entries)
    return 1 + (k + square) // 2


def separated():
    assert [2 * d for d in range(0, 7, 2) if 2 * d == 6] == []
    assert 1 + (30 - 2) // 2 == 15
    rows = set()
    for d in range(0, 6, 2):
        for x, y in product(range(4), repeat=2):
            v = x, d-x, y, d-y
            if min(v) < 0 or max(v) > 3 or genus(d, 1, v):
                continue
            w = tuple(3 - a for a in v)
            rows.add((d, tuple(sorted(v)), genus(6 - d, 3, w)))
    assert sorted(rows) == [(0, (0,0,0,0), 10), (2, (0,0,2,2), 6),
                            (4, (1,1,3,3), 2)]
    print("b=3 short degree, multiplicities, long delta", sorted(rows))


def coefficients():
    t, U = sp.symbols('t U')
    T, R, g, p = [sp.Function(x)(t) for x in ('T', 'R', 'g', 'p')]
    P = p*U**4 + R*g*U**3 + sum(sp.Function(f'p{j}')(t)*U**j for j in range(3))
    N = U**3 + sp.Function('n1')(t)*U + sp.Function('n0')(t)
    X, Y = P/(T**2 * R**3), N/(T*R**2)
    M = ((X.diff(t)*Y.diff(U)-X.diff(U)*Y.diff(t)) * T**4 * R**6).expand()
    assert sp.simplify(M.coeff(U, 6) - (3*T*R*p.diff(t)
                       - (2*T.diff(t)*R+T*R.diff(t))*p)) == 0
    assert sp.simplify(M.coeff(U, 5) - 3*R**2*(T*g.diff(t)-T.diff(t)*g)) == 0
    print("M6 and M5 identities OK")



def ramification():
    t,u,v,w,h=sp.symbols("t u v w h")
    F=sp.expand((t*t+u*t+v)**3-(t*t+w*t+h)**2*(t*t+1))
    G=sp.groebner([F.coeff(t,i) for i in range(2,6)],h,w,v,u,domain=sp.QQ)
    for expr in (8*h - 3*u**2 - 12*v + 4, -3*u+2*w,
                 u**4 - 48*u**2 + 48*(v-1)**2, -u**3+12*u*v-12*u,
                 u**5 - 36*u**3):
        assert G.reduce(expr)[1]==0
    print("Row 29 degree-five ramification OK")

import sympy as sp
from math import comb
from sympy.polys.matrices import DomainMatrix

def ycheck():
    K = sp.QQ.algebraic_field(sp.I, sp.sqrt(5))
    a, j = map(K.from_sympy, (sp.I, sp.sqrt(5)))
    B=K.poly_ring("L")
    L=B.gens[0]
    b=-a
    i, q = (-9+j)/2, (-9-j)/2
    def p(t):return t*t+6*t+4
    def g(t):return -4*p(b)*(t-a)/(3*(b-a))
    cq=3*g(q)/(20*p(q))
    def c(t):
        return (t-a)*(t-q)/((b-a)*(b-q)) + cq*(t-a)*(t-b)/((q-a)*(q-b))
    ci=c(i)
    y=(6*ci-(g(i)/p(i)+4*ci/3))/2
    assert ci+y
    hb=K.one/((b-a)*(b-i)**2)
    ha= -2*L*a/((a-i)**2)
    hq=((ha*(q-b)-B(hb)*(q-a))/(a-b))*(q-a)*(q-i)**2
    kq=B(cq**2)-hq
    def prod(*factors):
        coeff=[B.one]
        for u in factors:
            new=[B.zero]*(len(coeff)+len(u)-1)
            for m,x in enumerate(coeff):
                for n,w in enumerate(u):
                    new[m+n]+=x*w
            coeff=new
        return coeff
    Hi=[B(ci),B.one]
    Hq=[kq,B(2*cq),B.one]
    Ni=prod(Hi,Hi,Hi,[B(-y),B.one],[B(-3*ci+y),B.one])
    Nq=prod(Hq,Hq,[B(-4*cq),B.one])
    def column(u,r):
        # U^u times R^m t^r
        m=(6-u)//2
        def dt(x,h):
            return B(sum(comb(m,j)*comb(2*j+r,h)*x**(2*j+r-h)
                         for j in range(m+1) if 2*j+r>=h))
        ans=[]
        for x,req in ((i,Ni),(q,Nq)):
            for l in range(4):
                ans.append(-req[l] if u==5 else (dt(x,0) if u==l else B.zero))
        ans.append(dt(i,1)*(-ci)**u)
        ans.append(dt(i,1)*u*(-ci)**(u-1) if u else B.zero)
        ans.append(dt(i,2)*(-ci)**u)
        # first t derivative at q, mod Hq
        r0,r1=B.one,B.zero
        for _ in range(u):
            r0,r1=-r1*kq,r0-2*r1*cq
        ans.extend([dt(q,1)*r0, dt(q,1)*r1])
        av=B(a**r)
        ans.append(-2*L if u==5 else av if u==3 else B.zero)
        ans.append(-L**2 if u==5 else av if u==1 else B.zero)
        ans.append(av if u==0 else -L*av if u==2 else B.zero)
        return ans
    # Gauge n_2 modulo T via translation of Y
    cols=[column(u,r) for u,d in enumerate([4,4,1,2]) for r in range(d+1)]
    cols.append(column(5,0))
    print("Size",len(cols),len(cols[0]))
    M=DomainMatrix(cols,(16,16),B)
    det=M.det()
    print("det",B.to_sympy(det))
    assert det and set(det.to_dict())=={(1,)}
if __name__=="__main__":
    separated()
    coefficients()
    ramification()
    ycheck()
