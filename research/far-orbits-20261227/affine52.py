"""Independent first-chart and integer tests for G2317-G2329."""
from math import gcd
from itertools import product
import sympy as S


def chart():
    L,w = S.symbols("L w")
    examples = 0
    for a,b in [(3,2),(4,7),(5,4),(7,3)]:
        # General polynomial pair, integrate its actual determinant.
        X = sum((i+1)*L**i*(w+i-3)**(1+i%3) for i in range(a+1))
        Y = sum((j+2)**2*L**j*(2*w-j+3)**(1+j%2) for j in range(b+1))
        P,Q = X.subs(L,0),Y.subs(L,0)
        dY = Y.diff(L)
        Jac = X.diff(L)*Y.diff(w)-X.diff(w)*dY
        J = S.integrate(S.expand(X*dY),(L,0,L))
        I = S.integrate(S.expand(Jac),(L,0,L))
        assert S.expand(X*Y.diff(w)-J.diff(w)-P*Q.diff(w)-I)==0
        assert S.expand(X*dY-J.diff(L))==0
        H = S.Poly(J-P*(Y-Q),L)
        assert H.nth(0)==0 and H.nth(1)==0
        examples += 1
    print("primitive and double-zero identities",examples)


def inverse_test():
    # Bare power-series arithmetic over Q at the second chart.
    from fractions import Fraction as F
    tests = 0
    for m,c in product(range(3,14),[-3,1,2,5]):
        def mul(a,b):
            return [sum(a[i]*b[j-i] for i in range(j+1)) for j in range(m)]
        def plus(a,b):
            return [x+y for x,y in zip(a,b)]
        def evaluate(a,x):
            y = [F(0)]*m
            for t in a[::-1]:
                y = mul(y,x)
                y[0] += t
            return y
        def unit_inverse(a):
            b = [1/a[0]]
            for j in range(1,m):
                b.append(-sum(a[i]*b[j-i] for i in range(1,j+1))/a[0])
            return b
        w = [F(0),F(1)]+[F(0)]*(m-2)
        phi = [F(0),F(c)] + [F(j*(-1)**j) for j in range(2,m)]
        theta = [F(0)]*m
        for j in range(1,m):
            theta[j] = -(w[j]+evaluate(phi,theta)[j])/c
        assert not any(plus(w,evaluate(phi,theta)))
        h = unit_inverse(theta[1:]+[F(0)])  # h=wL
        assert h[0]==-c
        for j in range(m):
            perturbed = h[:]
            perturbed[j] += F(7,3)
            trial = mul(w,unit_inverse(perturbed))
            defect = plus(w,evaluate(phi,trial))
            head = next((k for k,x in enumerate(defect) if x),m)
            assert head == min(j+1,m)
            tests += 1
    print("inverse-series perturbations",tests)


def integers():
    count = admissible = endpoints = 0
    for d,n,r in product(range(1,5),range(1,9),range(1,9)):
        m = d*n+2
        N = m+d
        h = m*r+1
        for i in range(1,n+1):
            j = n+1-i
            a,b = m*i,m*j-1
            p,q = a*r+i,b*r+j
            if gcd(p,q)>1:
                continue
            for v in range(1,min(a,b)+1):
                for V in range(min(i,j,v)+1):
                    count += 1
                    A = r*v+V
                    W = r*v*(v-1)+2*(v-1)*V-m*V*(V-1)
                    tau = n*((N*r+1)*v+d*V)-W
                    assert r*W == A*A-h*V*V-r*A+r*(m-1)*V
                    assert tau == (p+q-1-r*v)*v+m*V*V-2*v*V > 0
                    assert m*(a*q-v-tau) == (a-v)*(h*(b-v)+1)-(v-m*V)**2
                    if v==a or (v==b and A<q):
                        assert a*q-v-tau <= 0
                        endpoints += 1
                    if A<min(p,q) and W>=0 and a*q-v-tau>=1:
                        assert v<min(a,b)
                        admissible += 1
    print("all integer tuples",count,"endpoint exclusions",endpoints,
          "pass necessary tests",admissible)


if __name__=="__main__":
    chart()
    inverse_test()
    integers()
    print("All exact checks passed. Existence of a global pair is not tested.")
