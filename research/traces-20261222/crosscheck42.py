"""A second implementation of the three finite edge searches.
It reads archived rows solely after the comparisons have been computed.
"""
import ast
from fractions import Fraction
from functools import cache
from math import gcd
from pathlib import Path

folder = Path(__file__).resolve().parent


@cache
def partitions(n):
    if not n:
        return ((),)
    return tuple((i,)+tail for i in range(1,n+1)
                 for tail in partitions(n-i) if not tail or tail[0] <= i)


@cache
def back(d,limit):
    result = set()
    for l in range(1,d):
        ends = list(back(l,limit))
        ends.extend((x,()) for x in range(l) if not x or x+2<=l)
        for x,tail in ends:
            for e in range(2,d):
                # (a'-L)K = (R-K)(L-D/ell)
                if l*e==d:
                    continue
                ratio = Fraction(e*(x-l), l*e-d)
                if ratio <= 0:
                    continue
                k = ratio.denominator
                r = k+ratio.numerator
                n, rem = divmod(d-l,k)
                if rem or (e-1)%k:
                    continue
                a = x+r*n
                if limit and a>limit:
                    continue
                if a <= d or r*l-k*x<r:
                    continue
                if tail and k*tail[0][1] >= r*tail[0][2]:
                    continue
                for mu in partitions(n):
                    if any(e*t==d for t in mu) or len(mu)*k>=e:
                        continue
                    if not tail and mu[0]*e<d:
                        continue
                    if all(t*e%d==0 for t in mu+(l,)):
                        continue
                    result.add((a,((e,r,k,l,mu),)+tail))
    return tuple(sorted(result))


@cache
def viable(m,j,width,p,q,direct):
    S = p+q
    # Test both divisor sets in (253b), without recovering s from gcd(J,Sm-1).
    if j<=1 or (m*S-1)*width<=S*j:
        return False
    for s in range(1,p+1):
        if (p%s and q%s) or (S*m-1)%s:
            continue
        v,rem = divmod(j*s,m*S-1)
        if not rem and j>m and gcd(s,S*v)==1:
            return True
    if direct:
        return False
    # Enumerate all possible new denominators, then the multiples of f in ell-1.
    for f in range(1,m+1):
        for n in range(1,j+1):
            if j%n:
                continue
            e = 1+n*f
            if e>=m*S or not e%m:
                continue
            ft = j//n
            fd,rem = divmod(ft*e,m)
            if rem or gcd(fd,f)>1 or fd>=width*f:
                continue
            for b in range(1,m//f+1):
                z = m-b*f
                for mu in partitions(b):
                    if not 2<=len(mu)*f+(z>0)<=e or any(r*e==m for r in mu+(z,)):
                        continue
                    children = [(r,r*fd-ft,fd) for r in mu]
                    if z:
                        if (fd*z-ft)%f:
                            continue
                        children.append((z,(fd*z-ft)//f,Fraction(fd,f)))
                    if all(x<0 or (0<x<j and viable(r,x,w,p,q,False))
                           for r,x,w in children):
                        return True
    return False


def profile(B,row):
    a,edges = row
    d = g = B
    out = []
    for e,r,k,l,mu in edges:
        beta = Fraction(e,d)
        if g % beta.denominator:
            return ()
        g = gcd(g,*mu)
        if g % beta.denominator==0:
            return ()
        for t in mu:
            j = t*(r-k)-(r*d-k*a)
            if j>0:
                if j<3:
                    return ()
                out.append((t,j,r-k,g,beta))
        a -= r*sum(mu)
        d = l
    return out


def okay(B,row,p,q,cap=None,exact_m=False):
    data = profile(B,row)
    if not data:
        return False
    if cap:
        bound = Fraction(cap-B,B)
        d = B
        for e,r,k,l,mu in row[1]:
            beta = Fraction(e,d)
            if beta>bound:
                return False
            if exact_m and beta<bound and any(i%bound.denominator for i in mu):
                return False
            d = l
    for t,j,w,g,beta in data:
        direct = g==1
        if cap and int(beta*g)==int(bound*g):
            direct = True
        if not viable(t,j,w,p,q,direct):
            return False
    return True


def small_tables():
    cube,odd,limits = [],[],[]
    for B in range(4,14):
        rows = back(B,0)
        print("unbounded",B,"count",len(rows))
        if B>=10:
            for cap in range(B+2,16):
                limits.extend((cap,B,a,t) for a,t in rows if okay(B,(a,t),3,2,cap))
        else:
            for row in rows:
                a,t = row
                data = profile(B,row)
                if not data:
                    continue
                for p in range(3,2*max(x[1] for x in data)+1,2):
                    if okay(B,row,p,2):
                        if p==3:
                            cube.append((B,a,t))
                        else:
                            odd.append((B,a,p,t))
    return cube,odd,limits


def total_tables():
    first,second = [],[]
    for B in range(6,32):
        for b in range(1,B):
            if B%b:
                continue
            for h in range(b+2,72):
                if b>1 and h==b+2:
                    continue
                A = h*(B//b)
                if A<B+9 or min(2*B,max(B+2,16))*(A+B)>71*B:
                    continue
                assert A<=50  # checked for every surviving pair before the bound is used
                for row in back(B,50):
                    a,t = row
                    u = gcd(B,t[0][0])
                    if not B+9<=a<=A or u%b or a%(B//u):
                        continue
                    if a<A and (b!=1 or u==1):
                        continue
                    data = profile(B,row)
                    if not data:
                        continue
                    for q in range(2,72//(A+B)+1):
                        if (A+B)*q>=72 or (B<8 and q==2):
                            continue
                        for p in range(q+1,q*max(j for m,j,w,g,v in data)+1):
                            if gcd(p,q)!=1 or (p==3 and B<10):
                                continue
                            if okay(B,row,p,q):
                                first.append(((A+B)*q,A,B,p,q,b,a,t))
                    if B<10:
                        continue
                    for m in range(max(16,B+2),2*B):
                        if m%b or (a*m)%B:
                            continue
                        if (A+B)*m<72*B and okay(B,row,3,2,m,True):
                            second.append(((A+B)*m//B,A,B,b,m,a,t))
    return first,second


def compare():
    cube,odd,limits = small_tables()
    first,second = total_tables()
    rc,ro,rl,rf,rs = [],[],[],[],[]
    for line in (folder/"roots.log").read_text().splitlines():
        if line.startswith("B "):
            B = int(line.split()[1])
        elif line[0].isdigit():
            a,t = line.split(maxsplit=1)
            rc.append((B,int(a),ast.literal_eval(t)))
    for line in (folder/"sweep.log").read_text().splitlines():
        if line.startswith("B ") and "cap" in line:
            words = line.split()
            B,cap = int(words[1]),int(words[4])
        elif line[0].isdigit():
            z = line.index("((")
            data = tuple(map(int,line[:z].split()))
            t = ast.literal_eval(line[z:])
            if len(data)==3:
                ro.append(data+(t,))
            else:
                rl.append((cap,B,data[0],t))
    for line in (folder/"forward.log").read_text().splitlines():
        if "((" not in line:
            continue
        z = line.index("((")
        data = tuple(map(int,line[:z].split()))
        (rf if len(data)==7 else rs).append(data+(ast.literal_eval(line[z:]),))
    for name,computed,old in [("p=3",cube,rc),("odd",odd,ro),("partial",limits,rl),
                              ("total Q",first,rf),("total m",second,rs)]:
        assert sorted(computed)==sorted(old),(name,computed,old)
        print(name,len(old),"matched")
    print("All independent comparisons passed.")


if __name__ == "__main__":
    compare()
