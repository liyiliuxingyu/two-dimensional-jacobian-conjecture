"""Test G3497–3502 on cyclic lifts of the seven-letter triple, in exact arithmetic."""
from math import factorial, lcm
from sympy.combinatorics import Permutation, PermutationGroup

n=7
identity=tuple(range(n))
z=(0,4,5,6,1,2,3)
gamma=(1,2,3,0,4,5,6)

def test(moduli):
    e=lcm(*moduli)
    def perm(action,shifts):
        ans=[]
        for k in moduli:
            start=len(ans)
            ans.extend(start+k*action[i]+(u+shifts[i])%k for i in range(n) for u in range(k))
        return Permutation(ans)
    Z=perm(z,[1,2,2,2,0,0,0])
    D=perm(gamma,[1,0,0,0,0,0,0])
    # In SymPy the left factor of a product acts first.
    P=(D*Z)**(-1)
    B=perm(identity,[2]*7)
    assert (Z**2)==B and (P**7)==B**(-4)
    assert (Z**(-14))*(P**(-14))==B
    G=PermutationGroup([Z,D])
    vecs={( (7*i-8*j)%e, i%2 ) for i in range(2*e) for j in range(e)}
    want=(factorial(n)//2)*e**(n-1)*len(vecs)
    order=int(G.order())
    assert order==want
    for i in range(1,n):
        vector=[0]*n
        vector[0]=1
        vector[i]=-1
        assert G.contains(perm(identity,vector))
    for i in range(2,n):
        s=list(range(n))
        s[0],s[1],s[i]=1,i,0
        assert G.contains(perm(s,[0]*n))
    print("e_i",moduli,"lcm",e,"total-sign image",len(vecs),"order",order)

if __name__=='__main__':
    for m in [(1,),(2,),(3,),(3,6),(2,3,4),(1,2,3,5)]:
        test(m)
