"""G172. Two quadratic divided differences, over Q."""
from sympy import expand, resultant, symbols


def check():
    s, p, a, b, d, e, f, g, h, i = symbols("s p a b d e f g h i")
    Q = [0, 1]
    for j in range(2, 7):
        Q.append(expand(s*Q[-1]-p*Q[-2]))

    A = -2*s-a
    B = s**3+a*s**2+b*s+d
    D = 3*s+e
    E = -4*s**3-3*e*s**2-2*f*s-g
    F = s**5+e*s**4+f*s**3+g*s**2+h*s+i
    first = A*p**2+B*p-1
    second = D*p**2+E*p+F
    assert expand(first-p*(Q[4]+a*Q[3]+b*Q[2]+d*Q[1])+1) == 0
    assert expand(second-Q[6]-e*Q[5]-f*Q[4]-g*Q[3]-h*Q[2]-i*Q[1]) == 0
    R = expand((A*F+D)**2-(A*E-B*D)*(B*F+E))
    assert R == expand(resultant(first, second, p))
    assert R.as_poly(s).degree() == 12 and R.coeff(s, 12) == -1
    K = expand(R.subs(e, 3*a/2)+(s+a/2)**12)
    print("degree 12, leading coefficient -1")
    for j, var, pivot, value in [(11, a, 1, 0), (10, f, -1, -2*b),
                                 (9, g, 1, 2*d), (8, h, 3, -5*b**2),
                                 (7, i, 3, -(2*b*d+8)/3)]:
        assert expand(K.coeff(s, j)-pivot*(var-value)) == 0
        print("coefficient", j, "forces", var, "=", value)
        K = expand(K.subs(var, value))
    assert expand(3*K.coeff(s, 5)+4*b*(31*b*d+10)) == 0
    assert expand(3*K.coeff(s, 1)-2*d**2*(b*d+7)) == 0
    assert expand(9*K.coeff(s, 2)-b**2*d**2+274*b*d-625) == 0
    assert 31*(-7)+10 != 0 and 9*K.coeff(s, 2).subs({b: 0, d: 0}) == 625
    print("G172: coefficients 5, 1 force b=d=0, then coefficient 2 is 625/9")


if __name__ == "__main__":
    check()
