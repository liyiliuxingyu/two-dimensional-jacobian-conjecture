"""Run the r=7 certificate with the same pivots and a graded rank proof."""
from triple34 import assemble,reductions
from graded34 import graded,monomials


if __name__=="__main__":
    assert __debug__
    r=7
    for d,p,b,c,t in reductions(r):
        w,e,G,z=assemble(r,t,p)
        h=6*r+1
        print(r,d,p,b,c,w,len(e),len(G[5]),len(monomials(w,h)),flush=True)
        bound,peaks=graded(w,e,p,h,trace=True)
        print(bound,peaks)
        assert bound==0
