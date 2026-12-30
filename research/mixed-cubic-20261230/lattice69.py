"""A triangular grid for the Dixon minor. Only integer determinants and differences."""
from flint import fmpz_mat, fmpz_poly
from dixon69 import M
from six69 import x,y,h,w


def tr(M):return [list(v) for v in zip(*M)]
def reduceM(M):
    rem=[]
    out=[]
    for row in M:
        g=next(x for x in row if x)
        for x in row:
            if x:g=g.gcd(x)
        assert all(not x or (x//g)*g==x for x in row)
        rem.append(g)
        out.append([x//g if x else x for x in row])
    return tr(out),rem
N,fac=reduceM(M)
N,fc=reduceM(N)

def first(data):
    while data:
        yield data[0]
        data=[b-a for a,b in zip(data,data[1:])]


def shifted(N,base,i,count):
    h0=base+i
    def spec(z):
        if not z:
            return fmpz_poly([])
        v=z.subs({'h':h0}).to_dict()
        assert all(a==b==k==0 and 0<=l<=13 for a,b,k,l in v)
        return fmpz_poly([v.get((0,0,0,i),0) for i in range(14)])
    A=[[spec(z) for z in row] for row in N]
    return [fmpz_mat([[f(2*h0+j) for f in row] for row in A]).det() for j in range(count)]


def main():
    assert len(N)==23 and all(len(row)==23 for row in N)
    value=fmpz_mat([[f(0,0,2,6) if f else 0 for f in row] for row in M]).det()
    assert value<0
    print("h=2,w=6: full minor negative. Residue modulo 1000000007",value%1000000007)
    D=13*23
    base=5
    for g in fac+fc:
        t=g.compose(x,y,h.n+base,2*(h.n+base)+w.n)
        assert t(0,0,0,0)>0 and min(t.coeffs())>0
        D-=g.total_degree()
    print("Removed positive factors of total degree",299-D)
    assert D==260
    rows=[list(first(shifted(N,base,i,D-i+1))) for i in range(D+1)]
    assert rows[0][0]>0
    nz=[]
    for j in range(D+1):
        for i,c in enumerate(first([r[j] for r in rows[:D-j+1]])):
            if c<0:
                raise AssertionError((i,j))
            if c:
                nz.append((i,j))
    print("Integer determinants",(D+1)*(D+2)//2,"strictly positive differences",len(nz))
    print("Total and separate degrees",max(i+j for i,j in nz),max(i for i,j in nz),max(j for i,j in nz))
    print("Constant positive, all other differences nonnegative")
    print("Reduced constant modulo 1000000007",rows[0][0]%1000000007)


if __name__=="__main__":
    main()
