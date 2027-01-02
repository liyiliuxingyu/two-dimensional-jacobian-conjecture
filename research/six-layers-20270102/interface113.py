"""Check the interface between the two exact calculations and the Lean input."""
import io
import json
import re
from pathlib import Path
from contextlib import redirect_stdout
import layers113 as a
import direct113 as b

def solve_both():
    out=io.StringIO()
    with redirect_stdout(out):
        det,T,par,res=a.work(*a.cross_check())
        det2,M,values=b.check()
    assert det==det2
    def evaluate(poly,v):
        x,y,z=v
        return b.dot(c*((x**i*y**j*z**k)%29) for (i,j,k),c in poly.items())
    checked=0
    for s,D in zip(b.samples,values):
        for K,table in T.items():
            for i,row in enumerate(table):
                for h,poly in row.items():
                    assert evaluate(poly,s)==D[K,i,h]
                    checked+=1
        for name,poly in par.items():
            assert evaluate(poly,s)==D[name]
            checked+=1
    print("layer and parameter evaluations",checked)
    # A discarded w^7*pi^25 at level four would give an additional
    # -8*B*w^5*pi^23. The direct test restores that discarded column.
    p=res[4,25]
    rows=[a.mul(p,{(2,0,0):1}),a.mul(p,{a.Y:1})]
    rows.extend(a.mul(res[5,i],{a.X:1}) for i in (26,30))
    rows.extend(res[6,i].copy() for i in (23,27,31))
    a.acc(rows[4],a.mul(p,par["B"]),8)
    basis=[(6,0,0),(4,1,0),(2,2,0),(0,3,0),(3,0,1),(1,1,1),(0,0,2)]
    assert all(set(row)<=set(basis) for row in rows)
    assert M==[[row.get(e,0) for e in basis] for row in rows]
    print("row 5 correction 8B at T=0",*[a.digs(a.scalar(par["B"].get(e,0),8))[0]
                                    for e in [(2,0,0),a.Y]])
    print("all weight six entries agree after one row operation",len(M)**2)
    return det

def vectors(det):
    src=Path(__file__).with_name("FiberTable.lean").read_text(encoding="utf8")
    names=["H","dH","lastG","lastF","blockOne","blockTwo","blockThree",
           "blockFour","blockFive","blockSix","lastMatrix"]
    defs=re.findall(r"^def (\w+) : List ℕ := (\[[\d,]+\])$",src,re.M)
    assert [x for x,_ in defs]==names
    f,g=a.ordinary_edge(a.table)
    data=[a.ht,[i*x%29 for i,x in enumerate(a.ht) if i],g[5],f[8]]
    data.extend([a.trim(a.digs(d)) for d in det])
    for (name,seq),row in zip(defs,data):
        assert json.loads(seq)==row,name
    assert len(data)==11
    print("Lean definitions matched",*names)

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    vectors(solve_both())
    print("PASS - vector identities checked against the full table")
