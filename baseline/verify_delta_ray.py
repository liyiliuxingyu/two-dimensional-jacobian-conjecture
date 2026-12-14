"""Certified marked order-four contact, its singular branch and its paired meridians."""
import sympy as sp
from fractions import Fraction as F
from verify_fifth_non_even import A,C,U,V,W,b,x,y,variables,der,jets,value,height
from ray_certificate import Ball,flip_t

delta=sp.expand(der(x,2)*der(y,3)-der(y,2)*der(x,3))
system=[der(x),sp.expand(der(y)-sp.Rational(3,2)*(b**3+A*b+C)*der(x))]+jets[:3]+[delta]
jacobian=sp.Matrix(system).jacobian(variables)
x2,x3,x4,x5=[der(x,k)/sp.factorial(k) for k in range(2,6)]
y2,y3,y4,y5=[der(y,k)/sp.factorial(k) for k in range(2,6)]
fifth=sp.expand(x2**2*y5-x2*y2*x5-2*x3*(x2*y4-y2*x4))

def enclose(center):
    # Use numerical inversion only for proposing the constant matrix Q.
    pt=[sp.Rational(r)+sp.I*sp.Rational(i) for r,i in center]
    trial=jacobian.subs(dict(zip(variables,pt))).evalf(64).inv()
    def as_ball(z):
        r,i=z.as_real_imag()
        return Ball(str(r.evalf(58)),str(i.evalf(58)))
    Q=[[as_ball(trial[i,j]) for j in range(6)] for i in range(6)]
    c=[Ball(r,i) for r,i in center]
    assert all(not e.rad for e in c)
    radius=F(1,10**45)
    z=[e+Ball(rad=radius) for e in c]
    values=[value(e,c) for e in system]
    J=[[value(jacobian[i,j],z) for j in range(6)] for i in range(6)]
    def dot(row,vec):
        return sum(a*b for a,b in zip(row,vec))
    step=max(dot(row,values).upper() for row in Q)
    bound=max(sum((int(i==j)-dot(row,col)).upper()
                  for j,col in enumerate(zip(*J))) for i,row in enumerate(Q))
    assert 4*step<radius and 4*bound<1
    assert all(value(e,z).lower()>0 for e in (V,U-1,jets[3],x2,fifth))
    return z

def heights(z):
    xp,yp=([value(e,z) for e in seq] for seq in (x,y))
    xb=list(map(Ball,[0,0,1,0,0,0,1]))
    yb=list(map(Ball,[0]*5+[F(3,5),0,0,0,1]))
    B,D=height(xb,yb,xp,yp),height(xp,yp,xp,yp)
    assert all(v.lower_int()==0 for v in D[0]+B[0][34:])
    assert B[0][33].lower_int()>0
    return B,D

def only_marked_critical(z):
    # Synthetic division of the derivative by (t-b), ascending powers of t.
    def divide(poly):
        quotient=[]
        a=Ball()
        for j in range(len(poly)-1,1,-1):
            a=a*z[-1]+j*value(poly[j],z)
            quotient.append(a)
        return quotient[::-1]
    p=divide(x)
    q=divide(y)
    assert (len(p),len(q))==(5,8)
    matrix=[]
    for poly in (p,q):
        for j in range(12-len(poly)):
            matrix.append([Ball()]*j+poly+[Ball()]*(11-len(poly)-j))
    # Nonzero certified pivot at every step suffices for invertibility.
    for k in range(11):
        i=max(range(k,11),key=lambda j:matrix[j][k].lower_int())
        matrix[k],matrix[i]=matrix[i],matrix[k]
        assert matrix[k][k].lower_int()>0
        for i in range(k+1,11):
            factor=matrix[i][k]/matrix[k][k]
            for j in range(k+1,11):
                matrix[i][j]=matrix[i][j]-factor*matrix[k][j]

center=[('-0.0268891337786122657004916510425679327807110669049350220161682521',
  '0.809464441700574215384412539626170042663150945719185603516974819'),
 ('-0.00243987546460270933168557465209207490948585420166530917934111501',
  '-0.00188103173971738495515031676113690426720043179103915179246948821'),
 ('0.701809540221046617783797374790087975196543548580265815423899620',
  '0.0447667742449475679700140122446162985784132875917104911158878588'),
 ('0.00167616355704316323745911372597146146693826190110836796931131895',
  '-0.000789036150005458801823552105247076048584791254466397689587631629'),
 ('0.0000823276189201000134289716471167741898800470626609895851519559288',
  '0.291832203256443559335122628591260127536117458572682718838294065'),
 ('-0.0404823757445022829113691855709018396475287199527507969491623624',
  '0.0406831824008506613714543751108896995274679889281007330494284707')]

def check():
    z=enclose(center)
    only_marked_critical(z)
    print("Contraction, nonzero V, U-1 and c4, unique (2,5) singular parameter verified.")
    B,D=heights(z)
    a,d=[[flip_t(p,Ball(18)) for p in row] for row in (B,D)]
    # On |eta|<=1, t=18/eta, compare with the w term at eta=0.
    radius=F(1,100)
    for row in (a,d):
        main=row[1][0].lower()*radius
        tail=sum(u.upper()*radius**j for j,p in enumerate(row)
                 for i,u in enumerate(p) if (j,i)!=(1,0))
        assert main>F(19,100) and tail<F(9,1000)
    # The exact degree 33 established by contact gives an eta^9 factor.
    assert all(u.lower_int()==0 for u in a[0][:9])
    q=a[0][9:]
    assert q[0].lower()>F(2,10**15)
    assert q[1].lower()>F(6,10**15)
    assert sum(u.upper() for i,u in enumerate(q) if i!=1)<F(46,10**16)
    print("One transverse crossing and isolated matched heights for |t| >= 18.")
if __name__=="__main__":check()
