"""Match the two transcripts and normalization units to the Lean table."""
from pathlib import Path
from orbit114 import orbits,power,omega,negative,total,edge,sc,mul,digits,inv
import re
home=Path(__file__).resolve().parent
def parse(s):
    assert len(s)==4
    return sum("0123456789abcdefghijklmnopqrstu".index(x)*31**j for j,x in enumerate(s))
def data():
    groups=orbits()
    values=[]
    for L in groups:
        S=L[0];f,g=edge(S)
        x=negative(total(power(omega,j) for j in S))
        values.extend([x,sc(mul(f[8],g[5]),7)])
    for name,n in [("columns",15),("compress",9)]:
        rows=[s.split() for s in (home/(name+".log")).read_text("utf8").splitlines()
              if s.startswith("0-")]
        assert len(rows)==len(groups)
        for L,v in zip(groups,rows):
            assert v[0]=="-".join(map(str,L[0])) and len(v)==n+1
            values.extend(map(parse,v[1:]))
    assert len(values)==780 and all(values)
    return sorted(set(values))

def certificate(x):
    y=inv(x)
    a=digits(x);b=digits(y)
    s=[int(i==0)-sum(a[j]*b[i-j] for j in range(4) if 0<=i-j<4)
       for i in range(7)]
    z=0
    for i in (2,1,0):
        d=s[i+4]%31
        z+=d*31**i
        for j,h in enumerate((1,4,11,4,1)):s[i+j]-=d*h
    assert all(k%31==0 for k in s)
    return x,y,z

def verify():
    seq=data()
    src=(home/"OrbitUnits.lean").read_text("utf8")
    entries=src.split("def entries : List Entry := [",1)[1].split("]",1)[0]
    tuples=[tuple(map(int,m)) for m in re.findall(r"\((\d+),(\d+),(\d+)\)",entries)]
    assert len(tuples)==len(seq)==670
    assert tuples==[certificate(x) for x in seq]
    assert "def H : List ℕ := [1,4,11,4,1]" in src
    assert "def dec (n : ℕ) : List ℕ := [n%31,n/31%31,n/961%31,n/29791%31]" in src
    assert max(max(t) for t in tuples)<31**4
    print("values compared",780,"distinct",len(seq))
    print("first and last triples",tuples[0],tuples[-1])
    print("PASS - all normalization and determinant data agree with Lean")
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    verify()
