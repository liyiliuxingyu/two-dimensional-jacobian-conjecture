"""Certify even-polynomial seeds, with the full centered Jacobian.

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


class Seed:
    def __init__(self, m):
        assert m >= 3 and m % 2 == 1
        self.m = m
        self.n = 6*m
        self.M = (15*m+1)//2
        self.prec = 12*m + 48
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
            a = p[k-1] if k <= 3*m else 0
            if not proposal:
                a *= S[k]//D
            w = a-rem[6]-(S[2*m]*V[2][k-2*m] if k>=2*m else 0)
            if proposal:
                v = w/mp.mpf(6)
            else:
                v, leftover = divmod(w,6)
                assert not leftover and not v % 6
            for r in range(1,10):
                V[r][k] = r*v + rem[r]
        c = [4*(5*V[9][k]+3*S[2*m]*V[5][k-2*m])*S[M-k]
             for k in range((9*m+1)//2, M+1)]
        h = [30*V[3][k]*S[M-k] for k in range(M+1)]
        if full:
            df = [[h[(i-j)//2] if (i-j)%2 == 0 else 0 for j in range(2,n+1)]
                  for i in range(9*m+1, 9*m+n)]
            return [ci for z in c[:-1] for ci in (z,0)][:-1],df,c[-1]
        return c[:-1],[[h[i-j] for j in range(1,3*m+1)] for i in range((9*m+1)//2,M)]

    def propose(self, row):
        D = self.D
        p = [round(Q(x)*D) for x in row.split()]
        assert len(p) == 3*self.m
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
            for u in (0,1):
                ii = jj = range(u,len(jac),2)
                b = mp.matrix([[jac[i][j] for j in jj] for i in ii])
                inv = mp.inverse(b)*(20*D)
                for i in range(inv.rows):
                    for j in range(inv.cols):
                        y[jj[i]][ii[j]] = int(mp.nint(inv[i,j]))
            p = [int(mp.nint(D*x)) for x in p]
        return p,y

    def certify(self,p,y):
        D, L, n, m = self.D, self.L, self.n, self.m
        assert len(p)==3*m and len(y)==n-1 and all(len(row)==n-1 for row in y)
        assert all(type(k) is int for row in [p]+y for k in row)
        assert max(map(abs,p)) < 20*D
        c,a,A = self.jet(p,True)
        err = mul(y,a)
        for i in range(n-1):
            err[i][i] -= D*L
        step = mul(y,[[z] for z in c])
        rho = Q(1,10**(12*m+22))
        assert norm(step)*2 < D*L*rho
        assert norm(err)*16 < D*L
        assert norm(y)<10**10*D
        assert 21*Q(1,31) + Q(1,2)**6 + Q(1,32)**(2*m)/4 < 1
        assert 2**6-4*Q(1,32)**(2*m) > 2
        assert n*12*32**self.M*rho*10**10/(1-rho) < Q(1,16)
        assert n*12*32**self.M*rho < Q(1,10**20)
        assert abs(A)*10**12>L
        return abs(Q(A,L))


def main():
    lines = Path(__file__).with_name('even9.txt').read_text(encoding='ascii').splitlines()
    assert len(lines) == 37
    for m, count in ((3,14),(5,17),(7,6)):
        seed = Seed(m)
        values = []
        for line in lines:
            if len(line.split()) == 3*m:
                values.append(seed.certify(*seed.propose(line)))
        assert len(values) == count
        values.sort()
        assert min(b-a for a,b in zip(values,values[1:])) > Q(2,10**8)
        orbit = 4*m//gcd(4*m,15*m+1)
        print(f'B6-27: m={m} {count} real seeds, {orbit*count} distinct phases/coefficients.')
    print('All full Jacobians invertible; absolute coefficient gaps > 1e-8 before phases.')
    print('These checks certify the seeds only.')


if __name__ == '__main__':
    main()
