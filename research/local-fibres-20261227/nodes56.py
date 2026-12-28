"""Finite checks for first and deeper positive nodes, G3002--G3033."""
from collections import Counter
from itertools import combinations_with_replacement
from math import gcd, lcm, comb
from fractions import Fraction

def check(f,L,mu,s,j,c):
    v=len(mu)
    n=1+f*s
    M=L+f*sum(mu)
    if j*M%n:
        return
    W=j*M//n
    J=s*W
    J0=J-j*sum(mu)
    js=[J0]+[j*u-W for u in mu]
    if 0 in js:
        return
    lam=gcd(M,J,*mu)
    phi=gcd(J,M)
    e=W//gcd(W,lam*j)
    if e==1:
        return
    child=[gcd(u,b)for u,b in zip([L]+list(mu),js)]
    P=sum(max(0,b) for b in js)
    assert W==j*M-f*J and sum(js)==(s-v)*W and j*L-W==f*J0
    assert all(h%lam==0 for h in child) and phi%(lam*e)==0
    assert 0<P<J and (e*P)%W==0
    if P*e<J:
        if c['excluded by degree']==0:print('first degree obstruction:',f,L,mu,s,j,W,J,P,lam,e)
        c['excluded by degree']+=1
    assert J-P==sum(min(j*u,W) for u in mu)+min(J0,0)
    extra=int(L==0)
    if extra:
        assert f>1 and e%f==0 and W%f==0 and -J0==child[0]==W//f
    cut=v*W-extra*(W//f)
    assert cut==J-sum(js[extra:])>0
    assert cut%lam==0
    twice=2*lam+v*W-phi-sum(child)
    assert twice>=0 and twice%(2*lam)==0
    # Check using the actual boundary component count.
    assert 2*lam-twice-phi-sum(child[extra:])==-cut
    # And independently from all local degrees of Psi.
    excess=sum(abs(b)-h for b,h in zip(js,child)) + (J-phi)
    assert excess-2*P==twice-2*lam
    c["kept"]+=1
    c["absent zero" if extra else "present zero"]+=1
    if L==0 and v==1:
        q0=W//f
        d,h=q0//lam,mu[0]//lam
        assert W==f*q0 and J==f*s*q0 and j*mu[0]==n*q0
        assert n%h==j%d==0 and gcd(h,s*f)==gcd(d,f)==1
        assert e==f and phi==f*lam and child[1]==lam
        assert twice==lam*(f-1)*(d-1)
        assert P==lam*d*(n-f)
        assert J//phi==s*d and P//lam-J//phi==(f-1)*(s-1)*d
        assert lcm(lam,Fraction(j,W).denominator)==phi
        c["one actual child"]+=1
        if s==1:
            assert J==f*js[1] and d==js[1]//lam
            c["one actual child s=1"]+=1

def all_nodes():
    c=Counter()
    for f in range(1,7):
        for L in range(int(f==1),12):
            for v in range(1,4):
                for mu in combinations_with_replacement(range(1,7),v):
                    for s in range(v,v+4):
                        for j in range(1,19):
                            if gcd(j,f)==1:check(f,L,mu,s,j,c)
    print("nonresonant integer nodes:",sorted(c.items()))

def polynomial_examples():
    for f in range(2,15):
        for s in range(1,21):
            values=[Fraction(comb(s-1,a),1+f*a)for a in range(s)]
            diff=[c*(1+f*a) for a,c in enumerate(values)]
            expected=[1]
            for _ in range(s-1):
                expected=[a+b for a,b in zip([0]+expected,expected+[0])]
            assert diff==expected
            a=sum(c*(-1)**i for i,c in enumerate(values))
            b=Fraction(1)
            for k in range(1,s):
                b*=Fraction(k*f,k*f+1)
            assert a==b>0
    print("one-child integrals (formal derivative and normalized value): 260")

if __name__=="__main__":
    polynomial_examples()
    all_nodes()
