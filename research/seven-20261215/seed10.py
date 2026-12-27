"""Certify seeds with 4-divisible coefficient indices, with the full centered Jacobian.

The approximate search and mpmath are dispensable proposal mechanisms.
Acceptance uses integers and fractions.  Execute with Python 3 without -O.
"""
from fractions import Fraction as Q

from pathlib import Path
from math import gcd

import mpmath as mp

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")


def norm(m):
    return max(sum(map(abs, row)) for row in m)


def mul(u,v):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*v)] for row in u]


class Quarter:
    def __init__(self, m):
        assert m >= 3 and m % 4 == 1
        self.m = m
        self.n = 6*m
        self.r = 3*m//2
        self.M = (15*m+1)//4
        self.prec = 6*m + 48
        self.D = 10**self.prec
        self.S = [pow(36*self.D, k) for k in range(self.M+1)]
        self.L = 20*self.S[-1]

    def jet(self, p, full=False, proposal=False):
        n, m, M, D, S = self.n, self.m, self.M, self.D, self.S
        if proposal:
            S = [mp.mpf(1)]*(M+1)
        V = [[1] + [0]*M for _ in range(10)]
        for k in range(1, M+1):
            rem = [0] * 10
            for r in range(2, 10):
                rem[r] = rem[r-1] + sum(
                    V[r-1][i]*V[1][k-i] for i in range(1, k))
            a = p[k-1] if k <= self.r else 0
            if not proposal:
                a *= S[k]//D
            w = a-rem[6]-(S[m]*V[2][k-m] if k>=m else 0)
            if proposal:
                v = w/mp.mpf(6)
            else:
                v, leftover = divmod(w,6)
                assert not leftover and not v % 6
            for r in range(1,10):
                V[r][k] = r*v + rem[r]
        c = [4*(5*V[9][k]+3*S[m]*V[5][k-m])*S[M-k]
             for k in range((9*m+3)//4, M+1)]
        h = [30*V[3][k]*S[M-k] for k in range(M+1)]
        if full:
            df = [[h[(i-j)//4] if (i-j)%4 == 0 else 0 for j in range(2,n+1)]
                  for i in range(9*m+1, 9*m+n)]
            values = [0]*(n-1)
            values[2::4] = c[:-1]
            return values, df, c[-1]
        return c[:-1],[[h[i-j] for j in range(1,self.r+1)] for i in range((9*m+3)//4,M)]

    def propose(self, row):
        D = self.D
        p = [round(Q(x)*D) for x in row.split()]
        assert len(p) == self.r
        with mp.workdps(self.prec+50):
            p = [mp.mpf(x)/D for x in p]
            for _ in range(9):
                f,a = self.jet(p,proposal=True)
                dp = mp.lu_solve(mp.matrix(a),mp.matrix(f))
                p = [x-y for x,y in zip(p,dp)]
                if max(map(abs,dp))*D < 1:
                    break
            jac = self.jet(p,True,True)[1]
            y = [[0]*len(jac) for _ in jac]
            for u in range(4):
                ii = jj = range(u,len(jac),4)
                b = mp.matrix([[jac[i][j] for j in jj] for i in ii])
                inv = mp.inverse(b)*(20*D)
                for i in range(inv.rows):
                    for j in range(inv.cols):
                        y[jj[i]][ii[j]] = int(mp.nint(inv[i,j]))
            p = [int(mp.nint(D*x)) for x in p]
        return p,y

    def certify(self,p,y):
        D, L, n, m = self.D, self.L, self.n, self.m
        assert len(p)==self.r and len(y)==n-1 and all(len(row)==n-1 for row in y)
        assert all(type(k) is int for row in [p]+y for k in row)
        assert all(y[i][j] == 0 for i in range(n-1) for j in range(n-1) if (i-j)%4)
        assert max(map(abs,p)) < 20*D
        c,a,A = self.jet(p,True)
        err = mul(y,a)
        for i in range(n-1):
            err[i][i] -= D*L
        step = mul(y,[[z] for z in c])
        rho = Q(1,10**(6*m+22))
        assert norm(step)*2 < D*L*rho
        assert norm(err)*16 < D*L
        assert norm(y)<10**10*D
        assert 21*Q(1,31) + Q(1,2)**6 + Q(1,32)**(m)/4 < 1
        assert 2**6-4*Q(1,32)**(m) > 2
        assert n*12*32**self.M*rho*10**10/(1-rho) < Q(1,16)
        assert n*12*32**self.M*rho < Q(1,10**20)
        assert abs(A)*10**12>L
        return abs(Q(A,L))


def main():
    rows = Path(__file__).with_name("seed10.txt").read_text(encoding="ascii").splitlines()
    assert len(rows) == 25
    for m, count in [(9, 12), (13, 13)]:
        seed = Quarter(m)
        vals = sorted(seed.certify(*seed.propose(row))
                      for row in rows if len(row.split()) == seed.r)
        assert len(vals) == count
        assert min(b-a for a, b in zip(vals, vals[1:])) > Q(2, 10**10)
        phases = 4*m//gcd(4*m, 15*m+1)
        assert phases == m
        print(f"B6-32 m={m}, {count} seeds, {count*phases} distinct coefficients.")
    print("Full Jacobian and contraction bounds certified; before phases |A| gaps > 1e-10.")


if __name__ == "__main__":
    main()
