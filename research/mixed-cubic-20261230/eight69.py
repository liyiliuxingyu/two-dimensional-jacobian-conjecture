"""The three-row obstruction after the fourth-layer specialization.
All computations over Q(h,w). The columns are the constants, z6 and z8.
"""
from sympy.polys.fields import field
from math import comb
import sympy as sp
from functools import cache
K,h,w = field("h,w",sp.QQ)
n=2*w+h+1
alpha=w+h/3
b=(1+(h**2+3*h*w+h+w)**2/(3*h*(h+1)**2*(h+2*w)))/4
c=(2*h**2+5*h*w+2*h+3*w)/(2*b*(h+1)*(h+2*w))
H=1-4*b
T=H/(2*alpha-n+1)
one,zero=K.one,K.zero
beta=alpha-K(2)/3

@cache
def coeff(row,j,k):
    if j==0 and k==0:
        return b if not row else w*H/n-b*c+2*b
    if j==0 and k==1:
        return -2*b if not row else 2*b*c-1
    q=(alpha-1 if row==0 else beta)-j+1
    if k>=2:
        z=n+2-k
        return (z*coeff(row,j,k-2)-(q-z)*coeff(row,j,k-1))/(b*(2*q-z))
    r=n*coeff(row,j-1,0)
    s=(2*q-n+1)*coeff(row,j-1,1)
    u=(2*b*s-r)/(4*b-1)
    v=(2*r-s)/(4*b-1)
    return u/q if k==1 else coeff(row,j-1,0)-(u+b*v)/q

def choose(x,j):
    p=one
    for i in range(j):
        p=p*(x-i)/(i+1)
    return p

def J(i,k,z6=zero,z8=zero):
    total=zero
    for j,p,r,a in [(0,1/alpha,0,-1),(1,one,1,0),(3,z6,0,1),(4,z8,1,2)]:
        if i<j or not p:continue
        q=i-j
        total+=p*choose(alpha-K(2*j)/3,q)*sum(comb(q,s)*(c**(q-s) if q>s else one)*coeff(r,a+q,k+s) for s in range(q+1))
    return total


def main():
    assert 2*b*c-1 == (h**2+3*h*w+h+w)/((h+1)*(h+2*w))
    for i in range(1,3):
        assert J(i,i+1)==choose(w,i)*T/b**i
    assert J(2,2)==0

    def vals(x,y):
        return (J(3,4,x,y)-choose(w,3)*T/b**3,
                J(4,5,x,y)-choose(w,4)*T/b**4,
                J(4,4,x,y)-(n-3)*(w-2)*J(3,3,x,y)/(b*(n-4)))

    a,d,g=vals(zero,zero)
    b1,e,u=vals(one,zero)
    c1,f,v=vals(zero,one)
    # Adding the first column to each of the others preserves determinant.
    det=a*(e*v-u*f)-b1*(d*v-g*f)+c1*(d*u-g*e)
    assert det
    H,W=sp.symbols("h w")
    for name,P in [("numerator",det.numer),("denominator",det.denom)]:
        # Check all ordinary coefficients after h -> h+4, w -> w+8.
        p=sp.Poly(P.as_expr(),H,W,domain=sp.ZZ)
        shifted=p.shift_list([4,8])
        vals_abs=shifted.coeffs()
        assert min(vals_abs)>0 or max(vals_abs)<0
        assert shifted.nth(0,0)!=0
        print(name,"degree",p.total_degree(),"nonzero terms",len(vals_abs),
              "at (4,8)",shifted.nth(0,0))
    print("Both shifted polynomials have constant sign and nonzero constant term")


if __name__ == "__main__":
    main()
