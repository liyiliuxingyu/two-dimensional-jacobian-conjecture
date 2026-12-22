"""G1207--1215: triangular first variation, signs, inversion and orbit identities."""
import sympy as s

B, v, w, r, p, a, l, m, y = s.symbols("B v w r p a l m y")


def binom(x, i):
    return s.prod(x-j for j in range(i))/s.factorial(i)


def entry(j, t):
    b = (j-1)/B
    return s.factor(b*binom(b-1, j-t)/binom(b, j))


def continuation(V):
    R = {}
    for j in range(2, len(V)+2):
        R[j] = s.factor((V[j-2]-sum(entry(j, t)*R[t] for t in R))/entry(j, j))
        assert s.cancel(sum(entry(j, t)*R[t] for t in R)-V[j-2]) == 0
    return s.factor(sum(entry(j+1, t)*R[t] for t in R))


def pos(name, z, u):
    values = []
    for f in s.factor(z).as_numer_denom():
        h = s.Poly(f.subs(B, y+3*u), y)
        assert min(h.all_coeffs()) > 0
        values.append(h.all_coeffs())
    print(name, "positive shifted numerator/denominator", values)


for u, h in [(3, 2), (4, 1)]:
    nu = (B+1)/u
    V = [-w]+([-r] if u == 4 else [])+[a-v, -v-u*(l+p)/B]
    z = s.cancel(continuation(V)+v+w+(l+2*p-w)/nu-m)
    A, C, W, U = [s.factor(z.diff(t)) for t in (p, v, w, r)]
    rest = s.factor(z-A*p-C*v-W*w-U*r)
    assert rest.free_symbols <= {B, l, m, a}
    print("u", u, "A,C,W,U:", A, C, W, U)
    pos("A", A, u)
    pos("2C+W+U", 2*C+W+U, u)
    if u == 3:
        pos("C+W-A", C+W-A, u)
    else:
        pos("2C+W+2U", 2*C+W+2*U, u)

    # X=1/t, L=l*t. The raw D,F correspond to d01 and f01 below.
    X, t = s.symbols("X t")
    M = u*h
    D, F, E = [sum(b*t**i for i, b in enumerate(s.symbols(letter+"0:"+str(n+1))))
               for n, letter in [(h+1, "D"), (M, "F"), (u, "E")]]
    d01 = s.expand(X**(h+1)*D.subs(t, 1/X))
    f01 = s.expand(X**M*F.subs(t, 1/X))
    e01 = s.expand(X**u*E.subs(t, 1/X))+M*l**(u+1)
    source = D**u-E*F-(l*t)**(u+1)*F.diff(t)
    target = d01**u-e01*f01+l**(u+1)*X*f01.diff(X)
    assert s.expand(X**(M+u)*source.subs(t, 1/X)-target) == 0
    var = D/(l*t)
    assert s.cancel((l*t*var.diff(t)/var).subs(t, 1/X) -
                    l*(h-X*d01.diff(X)/d01)) == 0
    assert s.cancel((var**(u-2)/(l*t)**2).subs(t, 1/X)*l**u-d01**(u-2)) == 0
    assert s.expand(
        (h+1)*(2*s.Symbol("c")-1)-h*(u*s.Symbol("c")-1)+1) == 0
    print("inversion and exponent checks passed")

d, b, j, z, P, delta, k = s.symbols("d b j z P delta k")
f = d**2+b*d+j
g3 = s.Poly(d**3-(d+delta)*f-P*(d-z)*f.diff(d), d)
assert s.expand(g3.nth(2)+b+delta+2*P) == 0
assert s.expand(g3.nth(1)+j+b*delta+P*(b-2*z)) == 0
assert s.expand(g3.nth(0)+delta*j-P*b*z) == 0
# j=-k P z, b=-k delta. The linear coefficient implies this trace.
assert s.expand((k+1)*b*b-(4+2*k)*j +
                (k*b*g3.nth(2)-2*k*g3.nth(1))).subs(
                    {j:-k*P*z, b:-k*delta}).expand() == 0

g4 = s.Poly(d**4-(d**2-b*d-j+delta)*f-P*(d-z)*f.diff(d), d)
assert s.expand(g4.nth(2)-b**2+delta+2*P) == 0
assert s.expand(g4.nth(1)-2*b*j+delta*b+P*(b-2*z)) == 0
assert s.expand(g4.nth(0)-j*j+delta*j-P*b*z) == 0
# z=k*b*j/P.
b1 = s.expand(g4.nth(1).subs(z, k*b*j/P)/b)
b2 = s.expand(g4.nth(0).subs(z, k*b*j/P)/j)
assert s.expand(2*b1-b2-g4.nth(2) - ((3+4*k)*j-(k+1)*b*b)) == 0
print("two orbit identities passed")
