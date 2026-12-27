"""Integer evaluations of the 50-column minor, including a safe degree bound."""
from curved36 import build, pair
from weight36 import degree, det, shifts
from hashlib import sha256

def main():
    if not __debug__:raise SystemExit("enable assertions")
    M=[{j:a for j,a in row.items() if j<50} for row in build(pair())]
    b=degree(M)
    assert b==2881
    print("row sum degree bound",b,flush=True)
    small=[det(M,n) for n in range(1,7)]
    assert small[0]==small[1]==0 and min(small[2:])>0
    print("n=1..6 signs 0 0 + + + +",flush=True)
    V=shifts([det(M,n) for n in range(7,8+b)])
    while V and not V[-1]:V.pop()
    print("degree",len(V)-1,flush=True)
    for h in range(7,101):
        assert V[0]<0
        if max(V)<0:break
        assert h<100
        for i in range(len(V)-1):V[i]+=V[i+1]
    assert h<101 and max(V)<0
    print("starting at",h,"negative through degree")
    print("sha256 signed lower hex differences with LF",
          sha256("\n".join(format(int(a),"x") for a in V).encode()).hexdigest())

if __name__=="__main__":main()
