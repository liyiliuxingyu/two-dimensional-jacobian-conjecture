"""Finite and symbolic cross-checks for G79–80a, not a geometric proof."""
from math import gcd
from sympy import symbols, diff, cancel, expand, Poly

if not __debug__:
    raise RuntimeError("Enable assertions")


def cubic():
    z,a,b,c,u=symbols('z a b c u')
    X=z**-2
    Y=z**-3+a/z+b*z+c*z**3+u*z**4
    F=Y**2-X**3-2*a*X**2-(a*a+2*b)*X-2*c-2*a*b
    assert Poly(cancel(F),z).nth(0)==0
    assert Poly(cancel(F),z).nth(1)==2*u
    assert expand(X*diff(Y,z)).coeff(z,-1)==0
    assert cancel(diff(X,z)*diff(Y,u)+2*z)==0
    w,g,h,f,df=symbols("w g h f df")
    # g'=h, f'=df in finite conormal coordinates.
    L=g**2/w**2
    leading=diff(L,w)*w*df-diff(L,g)*h*f
    assert cancel(w**2*leading+2*g*(h*f+g*df))==0
    print('G79 cubic, residue and leading differential identity verified.')


def gaps():
    pairs=0
    equality=[]
    for a in range(2,401):
        for b in range(2,a):
            if a%b==0:continue
            r=gcd(a,b)
            low=(a-r)*b-(r-1)*(a+2)
            assert low>=a+1+(r-1)**2
            pairs+=1
            if low<=a+1:
                equality.append((a,b))
    assert equality==[(3,2)]
    print('G79 a<=400: pole pairs, possible equality',pairs,equality)


def transfer():
    m,n,k,p,d,e,N,v=symbols("m n k p d e N v")
    q=p-k*n
    gamma=(k*m-k)*k*n+(k-1)*p
    b=k*(q+k*m*n)
    nu=d*(gamma-k*m)+1
    assert expand(nu-d*b-(1-d*(k*m+p)))==0
    lhs=d**2*(k*k*m*n/N+k*q/v)+(1-d*(k*m+p))/e
    j=symbols('j')
    assert cancel(3*lhs.subs({k:4,m:2*j+1,n:3*j+1,p:3-4*(2*j+1),
                              N:3*(2*j+1),v:5,e:2,d:1})-1)==0
    one_layer=m*n/(m+1)+(1-m-n)/2
    assert cancel(2*one_layer-(m-1)*(n/(m+1)-1))==0
    print('G80 torus and G80a transfer formulas verified.')


if __name__=='__main__':
    cubic()
    gaps()
    transfer()
