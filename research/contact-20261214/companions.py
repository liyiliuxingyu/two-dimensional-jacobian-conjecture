"""Exact checks for the real representatives and three- or four-puncture disks."""
from fractions import Fraction as F
from hashlib import sha256
from io import BytesIO
from math import comb
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import sympy as sp

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def prior_files(root):
    filename = 'JC-plane-fourth-marked-20261212-project.zip'
    content = (root / 'baseline' / 'prior-source' / filename).read_bytes()
    assert sha256(content).hexdigest() == '7dd2dea78c322b8c3888e25ba65f960b27ef4eaf916aed617ca612a101cd14d7'
    for _ in range(4):
        with ZipFile(BytesIO(content)) as src:
            for key in src.namelist():
                if key in ('verify_even_seven_marked_ray.py', 'verify_real_ray_31.py',
                           'verify_sextic_contact_bounds.py', 'verify_seven_orbits.py',
                           'verify_dstar_paired_meridians.py'):
                    yield key, src.read(key)
            content = src.read(next(k for k in src.namelist() if k.endswith('.zip')))


with TemporaryDirectory() as tmp:
    repo = Path(sys.argv[1]) if len(sys.argv)>1 else Path.cwd()
    for file, data in prior_files(repo):
        (Path(tmp) / file).write_bytes(data)
    sys.path.insert(0, tmp)
    import verify_even_seven_marked_ray as even
    import verify_real_ray_31 as odd
    import verify_sextic_contact_bounds as jets
    import verify_dstar_paired_meridians as star
    sys.path.pop(0)

U, A, W, X = even.U, even.A, even.W, even.square
K = even.Kp
assert sp.degree(X,U) == 6
assert all(int(sp.denom(b)) % 13 for b in sp.Poly(X,U).all_coeffs())
assert sp.degree(X,U)==6 and all(int(c.q)%13 for c in sp.Poly(X,U).all_coeffs())
assert K.eval(10)%13 == 0 and K.diff().eval(10)%13 != 0
q = X.subs(U,10)
assert (int(q.p)*pow(int(q.q), -1, 13))%13 == 7
assert 7 not in {i*i%13 for i in range(13)}
assert sp.resultant(K.as_expr(), X, U)/K.LC()**6 == sp.Rational(625,64)
print("K7 norm and local nonsquare verified.")

R = sp.Rational
bx = odd.box
sc = odd.scale


def interval(pair):
    return odd.Box(bx(pair[0]).lo, bx(pair[1]).hi)


def shifted_sign(bounds, start, step, sign):
    coeff = [interval(bounds[i]) for i in range(len(bounds))]
    assert all((v*(sign*step**i)).lo>0 for i,v in enumerate(odd.translate(coeff, bx(start))))


def solve_even():
    a,u,w=(interval(b) for b in even.boxes)
    f=[w,a*a+u,2*a,bx(1)]
    assert odd.translate(f,bx(F(-1,10)))[0].hi < 35*sc//100
    assert all(v.lo>0 for v in odd.translate(f,bx(F(-1,10)))[1:])
    shifted_sign(even.e_bounds, F(-1,10), 1, -1)
    # Negative sign representative evaluated at n=2 and larger.
    assert (odd.translate(f,bx(-2))[0]+w).lo>0
    assert (bx(12)-8*a+a*a+u).lo>0 and (bx(12)-4*a).lo>0
    shifted_sign(even.e_bounds, -2, -1, -1)
    shifted_sign(even.separate_terms(even.g.terms(),even.boxes), -2, -1, 1)
    # The other two roots never real when n>=2.
    assert (-12+8*a-4*u).hi<0 and (-12+4*a).hi<0
    c9=sum(h*jets.polynomial_power(R(9-4*i,6),even.q,18-4*i)[18-4*i]
           for i,h in enumerate(jets.HEIGHT))
    vars_=[A,U,W]
    coeff=-interval(even.val(-even.c[7],vars_,even.boxes))
    assert bx(-R(7,1000)).hi<coeff.lo and coeff.hi<bx(-R(6,1000)).lo
    assert even.val(c9+7*A*even.c[7]/3,vars_,even.boxes)[0]>0
    print("K7 real-height and orders 7,9 verified.")
    return [a,bx(0),u,bx(0),w]


def solve_odd():
    odd.check()
    x,y,c = odd.series_data()
    region = odd.real_solution(c)
    coeff = odd.evaluate(c[6],region)
    assert -12*sc//1000<coeff.lo and coeff.hi<-11*sc//1000
    assert odd.translate([odd.evaluate(v,region) for v in x],bx(R(62,100)))[0].hi<38*sc//100
    print("K31 crossing precedes W and seventh coefficients are ordered.")
    return region


evens = solve_even()
odds = solve_odd()


add, mul = odd.plus, odd.times


def minus(p):
    return [-v for v in p]


def implicit(region):
    xp,yp,_ = odd.series_data()
    x=[[odd.evaluate(c,region)] for c in xp]
    y=[odd.evaluate(c,region) for c in yp]
    x[0].append(bx(-1))
    sums=[[bx(6)]]
    for n in range(1,55):
        total=[]
        for j in range(1,min(n,6)+1):
            total=add(total,mul(x[6-j],[bx(n)] if n==j else sums[n-j]))
        sums.append(minus(total))
    moments=[None]
    power=[bx(1)]
    coeff=[[bx(1)]]
    for k in range(1,7):
        power=mul(power,y)
        moment=[]
        for i,h in enumerate(power):
            moment=add(moment,mul(sums[i],[h]))
        moments.append(moment)
        total=[]
        for j in range(1,k+1):
            total=add(total,mul(coeff[k-j],moments[j]))
        coeff.append(mul(total,[bx(-R(1,k))]))
    return coeff[::-1]


def cadd(x,y):
    return (add(x[0],y[0]),add(x[1],y[1]))


def cmul(x,y):
    return (add(mul(x[0],y[0]),minus(mul(x[1],y[1]))),
            add(mul(x[0],y[1]),mul(x[1],y[0])))


def cneg(x):
    return (minus(x[0]),minus(x[1]))


def rotated(region,degree):
    f=implicit(region)
    g=[]
    for j,row in enumerate(f):
        p=[v*((-1)**k) for k,v in enumerate(row)]
        g.append(((p,[]),([],minus(p)),(minus(p),[]),([],p))[j%4])
    mat=[ [([],[]) for _ in range(6)] for _ in range(6)]
    for i in range(7):
        for j in range(i):
            z=cadd(cmul((f[i],[]),g[j]),cneg(cmul((f[j],[]),g[i])))
            for k in range(i-j):
                r,c=i-1-k,j+k
                mat[r][c]=cadd(mat[r][c],z)
    partial={0:([bx(1)],[])}
    for row in mat:
        new={}
        for mask,prod in partial.items():
            for j,z in enumerate(row):
                if (mask>>j)&1:
                    continue
                term=cmul(prod,z)
                if (mask>>(j+1)).bit_count()%2:
                    term=cneg(term)
                key=mask|(1<<j)
                new[key]=cadd(new.get(key,([],[])),term)
        partial=new
    parts=partial[63]
    coeff=[parts[k%2][k]*((-1)**(k//2)) for k in range(degree+1)]
    assert all(x.lo<=0<=x.hi for p in parts for x in p[degree+1:])
    if degree==28:
        coeff=minus(coeff)
    assert all(v.lo>0 for v in odd.translate(coeff,bx(R(1,2))))
    if degree==29:
        breaks=[R(326,1000)]+[R(j,1000) for j in range(330,501,5)]
        for a,b in zip(breaks,breaks[1:]):
            assert odd.positive_ray(coeff,bx(a),bx(b)),(a,b)
    else:
        # On the compact interval use Re f(-iR, exp(i*pi/4)*Z) at Z^2>=4/25.
        rows=[]
        for j in range(3):
            rows.append([v*(1,0,-1,0)[(j-k)%4] for k,v in enumerate(f[2*j])])
        for m in range(3):
            test=[]
            for j in range(m,3):
                test=add(test,mul(rows[j],[bx(comb(j,m)*R(4,25)**(j-m))]))
            assert odd.positive_ray(minus(test),bx(R(326,1000)),bx(R(1,2)))
    print("No rotated heights on D* segment, Bezoutian degree bound",degree)


rotated(evens,28)
rotated(odds,29)
r=star.R
assert sp.expand(star.expected_d.subs(r,sp.I*r)/sp.I-r*(27*r*r-4)**2*
                 (1000*r**4+96*r*r+15)**2*(5832000*r**6+1582416*r**4+47196*r*r-1)**4)==0
assert 5832000*R(35,100)**6+1582416*R(35,100)**4+47196*R(35,100)**2-1>0
print("D* discriminant on positive real axis verified.")
