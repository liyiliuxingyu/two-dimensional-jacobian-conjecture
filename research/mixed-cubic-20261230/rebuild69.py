"""Rebuild the G4115 determinants independently, from the two lower exponents."""
from pathlib import Path
import ast
import sympy as sp
from sympy import QQ
from sympy.polys.fields import field

K, h, u = field("h,u", QQ)
n, alpha = 3*h+1, 4*h/3
b = u**2/(4*u-1)
one, zero = K.one, K.zero
F, G = [one, one, b], [one, u]


def scale(a, P):
    return [a*x for x in P]


def add(P, Q):
    return [x+y for x,y in zip(P+[zero]*len(Q),Q+[zero]*len(P))][:max(len(P),len(Q))]


def mult(P, Q):
    v = [zero]*(len(P)+len(Q)-1)
    for i,x in enumerate(P):
        for j,y in enumerate(Q):
            v[i+j] += x*y
    return v


def dot(P, Y, j=0):
    assert len(P)+j <= len(Y)
    return sum(x*Y[i+j] for i,x in enumerate(P))


def moments(theta, v, w):
    # r_j = [t^(n-j)] const*F^(theta-5), 0 <= j <= 13.
    # Compute both basis solutions BEFORE specifying the two initial data.
    def solve(x,y):
        A = [x,y]
        for j in range(12):
            a = j-n
            c = theta-4
            A.append(-(a*A[-2]+(a+c)*A[-1])/(b*(a+2*c)))
        return A

    X,Y = solve(one,zero),solve(zero,one)
    F2 = mult(F,F)
    P = mult(mult(F2,F2),F)
    a,b1,c,d = dot(P,X),dot(P,Y),dot(P,X,1),dot(P,Y,1)
    det = a*d-b1*c
    assert det != 0
    # This is a formal identity in the parameter field. At an admissible
    # specialization, invertibility also follows from the stepwise lowering.
    A = add(scale((d*v-b1*w)/det,X),scale((a*w-c*v)/det,Y))
    assert dot(P,A) == v and dot(P,A,1) == w
    return A


def derivative(theta,c):
    # T_i=F^i [z^i](1+G/F*z+c/F*z^2)^theta, from the z-derivative.
    seq = [[one],scale(theta,G)]
    for i in range(2,7):
        seq.append(add(scale((theta-i+1)/i,mult(G,seq[-1])),
                       scale((2*theta-i+2)*c/i,mult(F,seq[-2]))))
    return seq


A = moments(alpha-1,b,-2*b)
B = moments(alpha-K(1)/3,b*(2*u-1),2*b-u)


def read(i,k,c,x,y,z=zero):
    total = zero
    for j,z,r,dist in [(0,1/alpha,A,-1),(1,one,B,0),(3,x,A,0),(4,y,B,1),(6,z,A,1)]:
        if j<=i and z:
            p = derivative(alpha-K(j)/3,c)[i-j]
            times = 5-dist-i+j
            assert times >= 0
            for _ in range(times):
                p = mult(p,F)
            total += z*dot(p,r,k)
    return total


def rows():
    c = -read(2,2,zero,zero,zero)
    x = -read(3,2,c,zero,zero)
    # Normalize R0 by first evaluating [t^(n-1)] F*A/alpha.
    tail = F
    for _ in range(5):
        tail = mult(tail,F)
    lead = dot(tail,A,1)/alpha
    R0 = (3*(n-1)-8*h)*b*lead
    R3 = -3*(n-1)*read(3,1,c,x,zero)
    R6 = (h-1)*R3**2/(2*h*R0)

    def data(y,z):
        def coeff(i,k):
            return read(i,k,c,x,y,z)
        # The leading coefficients of the two errors equal -J at n-3.
        # Compare the original operator at degree n-4. Keep the derivative of E5.
        error = -(n-3)*(3*coeff(6,3)+2*coeff(5,3))-R6
        return coeff(4,3),coeff(5,4),coeff(6,4),-error/(3*(n-3))

    # Recover the homogeneous minors from three evaluations, no division by slopes.
    vals = [data(*pair) for pair in [(zero,zero),(one,zero),(zero,one)]]
    a,r,s = vals
    minor1 = r[0]*a[1]-a[0]*r[1]
    minor2 = (r[0]*(a[2]*s[3]-a[3]*s[2])
              -a[0]*(r[2]*s[3]-r[3]*s[2])
              +s[0]*(r[2]*a[3]-r[3]*a[2]))
    scale1 = 3240*u**2*(4*h-1)*(2*u-1)**4/(4*u-1)
    scale2 = 6*(3*h-2)*(4*h-3)*(2*u-1)**2*scale1
    return scale1*minor1,scale2*minor2


def main():
    root = Path(__file__).resolve().parent.parent if __file__ != "<stdin>" else Path("research")
    prev = root/"punctured-chart-20261230"
    X,H = sp.symbols("X H")
    polys = []
    for expr,path,prefix,deg in zip(rows(),("six.log","seventh.log"),("M1 ","J "),(7,10)):
        record, = [line for line in (prev/path).read_text(encoding="utf8").splitlines()
                   if line.startswith(prefix)]
        array = ast.literal_eval(record.split(" = ",1)[1])
        assert len(array)==deg+1
        assert expr==sum(u**i*sum(h**j*c for j,c in enumerate(row)) for i,row in enumerate(array))
        polys.append(sum(X**i*sum(H**j*c for j,c in enumerate(row)) for i,row in enumerate(array)))
        print(path,"matched",sum(map(len,array)),"entries")
    R = sp.Poly(sp.resultant(*polys,X),H,domain=sp.ZZ)
    shifted = R.shift(5)
    assert R.degree()==102 and min(shifted.all_coeffs())>0
    print("Resultant degree",R.degree(),"all 103 shifted ordinary coefficients positive")
    print("Value at 5",shifted.nth(0))


if __name__ == "__main__":
    main()
