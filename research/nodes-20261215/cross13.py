"""Check the residue class in G183e symbolically with affine weights."""
import sympy as sp

if not __debug__:
    raise RuntimeError("Enable assertions")

B1,B3,T1,T3,U0,U2,R0,R2,V1,V3,Q1,Q3,k,d,r,w=vars_=sp.symbols(
    "B1 B3 T1 T3 U0 U2 R0 R2 V1 V3 Q1 Q3 k d r w")
classes=(1,3,1,3,0,2,0,2,1,3,1,3,0,0,0,1)
B=B1+B3
X=k+B
tx=3*B+4*(T1+T3)
S=2*(U0+U2)+2*k*(V1+V3)+r*w**2
ts=2*(4*R0+2*R2)+2*k*(V1+V3+2*Q1+2*Q3)+2*r*w**2
F=(-3*S**2 + S*(2*ts-2*X*tx+d*w+6*X**2-3*k*X)
   -X**2*ts+X**3*tx-2*d*w*X**2-r*d*w**3-3*X**4+3*k*X**3-k*r*w**2*X)
# Odd part of X F equals k g + B f.
expected=(B3**4*T1-2*B3**3*R0-6*B3*U0*U2
          +k**2*(-3*B3**2*Q3+3*B3*U2-3*B3*(V1**2+V3**2)-3*B3*R2))

def nu(n):
    n=abs(int(n))
    assert n
    return (n & -n).bit_length()-1


def check():
    count=0
    for mon,coef in sp.Poly(X*F-4*expected,*vars_,domain=sp.ZZ).terms():
        if sum(i*j for i,j in zip(mon,classes))%4!=1:
            continue
        count+=1
        # The displayed weights below are a lower bound on nu(term).
        # nu(B1)>1, nu(delta)>1+5p/3, nu(r)>1+4p/3.
        b=mon[0]
        K,D,R=mon[-4:-1]
        a=nu(coef)-2+b+D+R
        slope=3*K+5*D+4*R
        # q=min(1,2p). Check the endpoints p=0,1/2.
        assert a>=0 and 6*a+slope>=6, (mon,coef)
        assert 6*a+slope>6 or b+D+R>0, (mon,coef)
    print("G183e ignored terms in class 1",count)


if __name__=="__main__":
    check()
