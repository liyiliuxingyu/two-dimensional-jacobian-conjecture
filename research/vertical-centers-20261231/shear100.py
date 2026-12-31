"""Verify the shear formula independently by inverse Laurent expansion.
The mates Q are rational functions, not polynomial counterexamples.
"""
from fractions import Fraction as Q
from math import comb

def prod(a,b,m):
    v=[Q(0)]*(m+1)
    for i,x in enumerate(a[:m+1]):
        if x:
            for j,y in enumerate(b[:m-i+1]):
                v[i+j]+=x*y
    return v

def power(a,k,m):
    # f g'= k g f', g = f^k, f(0)=1
    assert a[0]==1
    g=[Q(1)]
    for n in range(1,m+1):
        g.append(sum(((k+1)*i-n)*a[i]*g[n-i] for i in range(1,min(n,len(a)-1)+1))/n)
    return g

def scalar(a,c):
    return [c*z for z in a]

def compare(m,k,h,v,tau,u):
    l=len(h)-1
    assert l>0 and h[-1] and tau
    n=m*(2+l)
    theta=Q(m,n)
    # P=z^(m+k)(z-1)^(m-k)*(v_hat+u/z)^m
    # R(z)=m*z*(z-1)/k, P*Q=R(z)*(v_hat+u/z)/m.
    # v_hat=tau*(h(z)+v). The rational Jacobian is one before scaling.
    H=list(reversed(h))
    H[-1]+=v
    H=scalar(H,1/h[-1])
    L=[Q(comb(m-k,i)*(-1)**i) for i in range(m-k+1)]
    predicted=h[-1]*prod(power(L,-Q(1,n),l),power(H,1-theta,l),l)[l]/(1-theta)
    # Direct coefficient extraction: lambda*[Y](P*Q) =
    # [z^0] (P*Q)' * (P/(lambda*z)^n)^(-1/n).
    c=l+1
    full=H+[u/(tau*h[-1])]
    norm=prod(L,power(full,Q(m),c),c)
    PQ=scalar(prod([1,-1],full,c),tau*h[-1]/k)
    dPQ=[(l+2-i)*PQ[i] for i in range(c+1)]
    direct=-n*prod(dPQ,power(norm,-Q(1,n),c),c)[c]
    assert direct==tau*predicted, (m,k,h,v,tau,u,direct,predicted)
    return predicted-v

count=0
for m in range(2,8):
    for k in range(1,m):
        for l in range(1,9):
            h=[Q((-1)**j*(j+2),j+1) for j in range(l+1)]
            values=set()
            for v,tau,u in [(0,1,0),(2,-3,1),(-5,4,-2),(4,2,7)]:
                values.add(compare(m,k,h,Q(v),Q(tau),Q(u)))
                count+=1
            assert len(values)==1
            kap=values.pop()
            if l==1:
                assert kap==h[0]+Q(m-k,2*m)*h[1]
            if m==3 and k==1 and l in (1,2,5,8):
                print("l",l,"kappa",kap)
print(f"{count} Laurent calculations; kappa independent of the lower shift, v and scaling")
