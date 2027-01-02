"""Generate the needed brackets by monomial exponents, working with abstract coefficients."""
from sympy import symbols, expand, binomial, expand_func, cancel

n,p,d,e,c,g,b,h,z0=symbols("n p d e c gamma b h Lambda")
x,y,L,M,a,u=symbols("x y L M a u")
V=[(0,0,1),(0,1,1),(0,2,b),(1,0,d),(1,1,e),(2,0,c),(2,1,g)]
# eps[i] bounds n minus the first error exponent. deg Y_i <= n - gap[i].
eps=(-1,-1,0,1,2,3,3,4)
gap=(1,2,2,3,3,4,4,5)


def J(i,k):return symbols("J"+str(i)+str(k))


def coefficient(i,k):
    value=0
    for f,r,scalar in V:
        j=i-f
        l=k+r-1
        if j<0 or l>eps[j]:
            continue
        assert l<gap[j]
        # Y^(3-f-r) X^r against Y^(p-j-n+l) X^(n-l)
        det=(3-f-r)*(n-l)-r*(p-j-n+l)
        value-=scalar*det*J(j,l)
    return expand(value)


def right():
    def power(m,v):
        return sum(expand_func(binomial(m,j))*v**j for j in range(4))
    f=x**2*y*u
    D=f+x**3*y**2*a
    rhs=(z0*power(h,D)+L*x**4*y**3*power(h-1,D)
         +M*x**5*y**4*(1+f)*power(h-2,D))
    data=expand(rhs)
    r3=data.coeff(x,3).coeff(y,2)
    check=expand(z0*(1+h*f+h*(h-1)/2*f**2+h*(h-1)*(h-2)/6*f**3)
        +r3*x**3*y**2+L*x**4*y**3+(h-1)*u*r3*x**5*y**3+M*x**5*y**4
        +((h-1)*u*L+(h-1)*r3**2/(2*h*z0))*x**6*y**4
        +(h-1)*(h-2)/2*u**2*r3*x**7*y**4
        +(h-1)*(L*r3/(h*z0)+u*M)*x**7*y**5)
    for j in range(8):
        assert cancel(data.coeff(x,j)-check.coeff(x,j))==0
    print("All right sides recovered through drop seven")


def main():
    eqs={(3,2):-3*(n-1)*J(3,1),(4,3):-3*(n-2)*J(4,2),
          (5,4):-3*(n-3)*J(5,3),(6,4):-(n-3)*(3*J(6,3)+2*d*J(5,3)),
          (5,3):-3*(n-2)*J(5,2)-(3*(n-3)-p+5)*J(5,3)-2*d*(n-2)*J(4,2),
          (7,5):-3*(n-4)*J(7,4),
          (7,4):-3*(n-3)*J(7,3)-(3*(n-4)-p+7)*J(7,4)
               -(n-3)*(2*d*J(6,3)+c*J(5,3))}
    for key,val in sorted(eqs.items()):
        assert expand(coefficient(*key)-val)==0
        print(key,coefficient(*key))
    right()


if __name__=="__main__":
    main()
