"""Local identities for the two-step case b=6; G3063--G3068."""
from math import gcd
from signednodes56 import profile

def metric():
    count=0
    for j in range(1,13):
        for f in range(1,7):
            if gcd(j,f)>1:continue
            for u in range(1,10):
                for v in range(1,7):
                    D=j*v-f*u
                    if D<=0 or gcd(u,v)>1:continue
                    for n in range(1,7):
                        for L in range(7):
                            M=L+v*n
                            for S in range(1,6):
                                if (u*M)%(1+v*S):continue
                                W=u*M//(1+v*S)
                                J=W*S
                                old=j*M-f*J
                                j0=J-u*n
                                assert f*W==v*old-D*M
                                assert v*(j*L-f*j0)==f*W+D*L==v*(old-D*n)
                                assert D*n<=old-1
                                count+=1
    print("width identities:",count)
def tables():
    for mu,pos,neg in [((4,1),[5],[1,1,3]),((5,),[7],[1,3,3])]:
        a,b,d,g,e,l,w=profile(3,0,mu,3,2)
        assert (a,b,d,g,e,l,w)==(pos,neg,sum(pos),1,3,1,3)
    good=bad=0
    for t in range(1,101):
        for n in range(1,3*t+1):
            if (t+n)%2:continue
            B=15*t+3*n
            s=B//6-1
            v=t+n-1
            a,h,D,g,e,l,W=profile(1,3,(15,)*t+(3,)*(n-1),s,1)
            assert a==[3]*t and h==[1]*n+[2]*(s-v)
            assert (g,e,l,W)==(1,2,3,6)
            assert (D>=s)==(n<=t+2)
            if D>=s:good+=1
            else:bad+=1
    print("two second profiles: OK; first profiles, pass/fail:",good,bad)
def difference():
    trials=0
    for f in range(1,501):
        for D in range(1,9*f+1):
            if (9*f)%D or gcd(f,D)!=1:continue
            M=6+9*f//D
            if M%3:continue
            j=D+2*f
            assert (D==1 and M==6+9*f) or (D==3 and f%3 and M==6+3*f)
            assert f*(2*M-3)==j*M-6*j
            trials+=1
    print("other zero-direction tests:",trials)
if __name__=="__main__":
    metric()
    tables()
    difference()
