"""Exact checks of signed forms, integral residues and the inverse in G638.
All comparisons are over rational functions or the integers.
"""
from itertools import product
from fractions import Fraction as F
from math import gcd
from sympy import Matrix, Rational, cancel, diag, eye, symbols


def identity(x, y):
    assert cancel(x-y) == 0, (x, y)


def symbols_check():
    # T=sum n_c/nu and A=sum (n_c/nu)^2/l_c stand for arbitrary sums.
    k, L, T, A, K = symbols("k L T A K")
    for kind,star in [("odd",k), ("mixed",1)]:
        m = 2*L+star
        a = (m-1)/2
        if kind=="odd":
            E = K-2*T
            N = T+(k-1)*E/(2*k)
            Q = A+E**2/(2*k)-K**2/2
        else:
            E = K-T
            N = T
            Q = A-2*E*T
        Z = K-2*N
        d = L*Z-T
        sq = L*Z**2-2*Z*T+A
        identity(d,a*K-m*N)
        identity(m*Q+a*K**2,m*sq-2*d**2)
        identity((m-2*L)*d/star,d)
    m = 2*L+k
    d = T+L/k
    sq = A+2*T/k+L/k**2
    identity(m*sq-2*d**2+d+m*(1-1/k),m-1+k*A+3*T+2*(L*A-T**2))
    identity(k*sq-d,k*A+T)
    j, l, v = symbols("j l v")
    identity(-(j/l)+(j-1)/l-(v*j-1),-v*j+1-1/l)
    identity(k*j/2-j/2+j-1-(k*j-1),-(k-1)*j/2)
    identity((1-1/k)/2+(k-1)/(2*k),1-1/k)
    mu,s,h,B,N,Ni,a,m,g = symbols("mu s h B N Ni a m g")
    D = a*g*h-m*N
    beta = s*D/h
    p = mu/s
    P = h*D/(m*s)
    identity(mu*(N+1)/h-Ni,mu/h+(a*mu*g-m*Ni-p*beta)/m)
    identity(m*(mu/h)**2*P,p**2*beta)
    print("G612 G636 G645 G646 G647 scalar identities passed")


def residues():
    trials = 0
    for l in range(1,21):
        for j in range(1,401):
            if (j+1)%l:
                continue
            for t in (1,j):
                for q in (0,1,7):
                    total = l*q+t
                    b,r = divmod(total,l)
                    extra = (l-r)*b*b+r*(b+1)**2-F(total**2,l)
                    assert extra == 1-F(1,l)
                    trials += 1
    print("G613 G636 G647 both charts: rounding tests",trials)
    tests = 0
    for k in (1,3,5,7,9):
        for length in range(1,6):
            m = k+2*length
            for row in product(range(-2,3),repeat=length):
                for shift in (0,1):
                    # Numerators of all coordinates over k
                    t = [k*z+shift for z in row]
                    energy = m*sum(x*x for x in t)-2*sum(t)**2
                    assert energy >= k*sum(t)
                    if k>1 and shift:
                        lhs = energy+k*sum(t)+m*k*(k-1)
                        if len(set(row))>1:
                            assert lhs >= (m-1+2*(length-1))*k*k
                            assert lhs*(k+1)**2 > m*k*k*(k+1)**2+length*k*(k+2)
                    tests += 1
    print("G645 G647 scaled norm tests",tests)


def matrices():
    tests = 0
    for n in range(1,5):
        for lengths in product((1,2,4),repeat=n):
            for last in (1,2,5):
                if last>1 and lengths[-1]!=1:
                    continue
                # use raw disjoint supports instead of constructing M by formula
                pos = [1]*(n-1)+[last]
                a = sum(x*y for x,y in zip(lengths,pos))
                m = 2*a+1
                rows = []
                t = 0
                for x,y in zip(lengths,pos):
                    rows.append([0]*t+[Rational(1,x)]*(x*y)+[0]*(a-x*y-t))
                    t += x*y
                U = Matrix(rows)
                o = Matrix([1]*a)
                M = U*(eye(a)-2*o*o.T/m)*U.T
                v = Matrix(lengths)
                inv = diag(*(Rational(x,y) for x,y in zip(lengths,pos)))+2*v*v.T
                assert M*inv == eye(n)
                R = Matrix([x*(j+2) for j,x in enumerate(lengths)])
                P = (R.T*M*R)[0]
                h,s = symbols('h s')
                mu = M*R*h/P
                d = (s+1)/h
                C = inv+(d-1/P)*R*R.T
                assert (C*M-d*R*R.T*M+R*mu.T/h-eye(n)).applyfunc(cancel).is_zero_matrix
                assert (C*mu-(s+1)*R).applyfunc(cancel).is_zero_matrix
                tests += 1
    print("G638 G640 G642 inverse and contraction tests",tests)


def arithmetic():
    pairs = [(mu,s) for mu in range(1,4) for s in range(2*mu,4*mu)
             if (2*s-3*mu)%7 == 0]
    assert pairs == [(3,8)]
    for mu,s in pairs:
        p = F(mu,s)
        assert mu*(2-3*p) >= 1+3*p*p
    print("G637 a=3 congruence candidates",pairs,"surviving 0")
    tests = 0
    for a in range(1,21):
        m = 2*a+1
        for e in range(1,101):
            if (e+2)%m:
                continue
            assert (a*e-1)%m == 0
            for j in range(-a*e//m,0):
                C = a*e+m*j
                if C<=0 or C!=gcd(e,j):
                    continue
                assert e%C == 0 and C < e and C%m == 1
                assert e//C%m == m-2 and m*(e+2*j) == 2*C+e
                tests += 1
    print("G627 divisor transitions",tests)


if __name__ == "__main__":
    symbols_check()
    residues()
    matrices()
    arithmetic()
