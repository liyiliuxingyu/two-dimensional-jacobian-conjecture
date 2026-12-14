"""Rational row certificate for an unordered pair of critical parameters.

The supplied list of pairs is a straight-line program. Only ideal containment
and the resulting leading monomials matter, not completeness of the list.
"""
from functools import cache
from math import gcd,lcm
import sympy as sp
from verify_seven_orbits import A,C,U,V,W,series_data,divides,shift
from verify_fifth_projection import K8,plus,diff,multiple,cancel
from fast_characteristic import integer_charpoly

t,R,S=sp.symbols("t R S")
variables=(R,S,A,C,W)
weights=(1,2,2,3,6)
@cache
def order(m):
    return sum(a*w for a,w in zip(m,weights)), *(-i for i in m[::-1])

def primitive(row):
    k=max(row,key=order)
    g=gcd(*row.values())
    if row[k]<0:g=-g
    return {m:c//g for m,c in row.items()}

def data():
    x,y,jets=series_data()
    def der(z):return sum(i*z[i]*t**(i-1) for i in range(1,len(z)))
    T=t**2-R*t+S
    dx=sp.rem(der(x),T,t)
    du=sp.expand(U-dx.coeff(t)/2)
    dv=sp.expand(V-dx.subs(t,0))
    assert not du.has(U,V) and not dv.has(U,V)
    assert not sp.expand(dx.subs({V:dv,U:du}))
    dy=sp.rem(der(y)-sp.Rational(3,2)*(t**3+A*t+C)*der(x),T,t)
    initial=[]
    for e in [dy.coeff(t),dy.subs(t,0)]+jets[:3]:
        f=sp.Poly(e.subs({V:dv,U:du}),*variables,domain=sp.QQ)
        p=f.clear_denoms(convert=True)[1]
        initial.append({m:int(c) for m,c in p.terms()})
    return initial,sp.Poly(du,*variables)

PAIRS=[
    (0, 1), (1, 5), (3, 5), (2, 5), (2, 7), (6, 8), (4, 8), (2, 6),
    (6, 12), (2, 11), (8, 9), (6, 7), (8, 10), (2, 17), (7, 17), (8, 18),
    (6, 17), (11, 17), (1, 20), (9, 18), (1, 22), (19, 24), (21, 23), (17, 23),
    (1, 16), (1, 15), (20, 22), (12, 19), (17, 25), (14, 22), (5, 14), (12, 13),
    (5, 36), (23, 37), (21, 36), (17, 36), (14, 36), (26, 37), (21, 40), (20, 39),
    (31, 37), (40, 42), (28, 39), (27, 38), (37, 40), (17, 34), (16, 29), (5, 29),
    (15, 22), (0, 33), (38, 54), (27, 54), (37, 55), (39, 54), (45, 54), (22, 58),
    (0, 57), (48, 56), (17, 32), (40, 60), (58, 59), (39, 59), (54, 57), (21, 58),
    (22, 57), (56, 62), (49, 56), (44, 49), (43, 56), (44, 47), (16, 35), (0, 35),
    (29, 51), (29, 36), (34, 50), (6, 50), (43, 80), (61, 80), (58, 71), (33, 70),
    (33, 57), (32, 69), (25, 69), (56, 68), (67, 81), (44, 67), (61, 66), (65, 81),
    (52, 75), (34, 75), (21, 51), (16, 20), (0, 78), (63, 89), (32, 88), (30, 87),
    (82, 86), (82, 85), (74, 85), (74, 81), (73, 82), (61, 82), (74, 84), (72, 84),
    (60, 84), (73, 74), (51, 52), (16, 22), (80, 109), (40, 96), (39, 95), (63, 105),
    (82, 104), (74, 103), (92, 102), (73, 102), (91, 101), (72, 101), (92, 100), (90, 100),
    (71, 100), (16, 76), (52, 124), (52, 97), (94, 111), (58, 111), (35, 78), (35, 57),
    (56, 123), (110, 115), (44, 115), (109, 114), (43, 114), (108, 119), (92, 119), (107, 118),
    (91, 118), (108, 117), (35, 76), (52, 134), (112, 133), (94, 133), (110, 131), (81, 131),
    (125, 130), (109, 130), (61, 130), (122, 140), (108, 140), (107, 139), (122, 138), (51, 79),
    (52, 155), (112, 150), (137, 149), (82, 149), (137, 148), (136, 148), (74, 148), (135, 137),
    (125, 137), (73, 137), (136, 147), (134, 147), (122, 152), (146, 167), (151, 166), (151, 156),
    (76, 78), (137, 163), (136, 162), (135, 161), (92, 161), (146, 177), (168, 173), (151, 173),
    (168, 170), (165, 176), (164, 175), (108, 175), (165, 174), (155, 174), (168, 186), (177, 181),
    (167, 181), (76, 178), (76, 112), (173, 180), (165, 184), (177, 190), (76, 189), (186, 188),
    (173, 188), (186, 196), (190, 195), (181, 195), (192, 197), (190, 199),
]

def leading_rows(initial):
    basic=[];rules={};table={};tested={}
    def reduce_at(row,m):
        if m not in table:
            d=next((d for d in basic[tested.get(m,0):] if divides(d,m)),None)
            if d is None:
                tested[m]=len(basic)
                return row
            table[m]=multiple(rules[d],diff(m,d))
        row=cancel(row,table[m],m)
        if row and max(row.values()).bit_length()>2000:row=primitive(row)
        return row
    def place(row):
        # Eliminate reducible monomials in descending order, including the tail.
        before=None
        while True:
            k=max((a for a in row if before is None or order(a)<before),key=order,default=None)
            if k is None:break
            before=order(k)
            row=reduce_at(row,k)
        lead=max(row,key=order)
        assert lead not in table
        assert all(order(m)[0]%4==order(lead)[0]%4 for m in row)
        basic.append(lead)
        rules[lead]=table[lead]=primitive(row)
    for row in initial:place(row)
    for a,b in PAIRS:
        i,j=basic[a],basic[b]
        z=tuple(max(r,s) for r,s in zip(i,j))
        place(cancel(multiple(rules[j],diff(z,j)),multiple(rules[i],diff(z,i)),z))
    assert len(rules)==203
    assert [min(m[i] for m in basic if m[i]==sum(m)) for i in range(5)]==[7,5,7,7,4]
    return rules

def matrix(rows,du):
    seen=set()
    def visit(m,j):
        if any(divides(a,m) for a in rows):return
        seen.add(m)
        for i in range(j,5):visit(shift(m,i),i)
    visit((0,)*5,0)
    assert [sum(order(m)[0]%4==a for m in seen) for a in range(4)]==[128,114,128,114]
    words=sorted((m for m in seen if order(m)[0]%4==0),key=order)
    def combine(terms,scale):
        den=lcm(*(q for (r,q),c in terms))
        out={}
        for (r,q),c in terms:
            u=den//q*c
            for a,h in r.items():out[a]=out.get(a,0)+u*h
        den*=scale
        g=gcd(*out.values(),den)
        return {a:h//g for a,h in out.items() if h},den//g
    @cache
    def normal(m):
        if m in seen:return {m:1},1
        d=next(d for d in rows if divides(d,m))
        v=diff(m,d)
        return combine([(normal(plus(a,v)),-c) for a,c in rows[d].items() if a!=d],rows[d][d])
    result=[combine([(normal(plus(a,m)),int(c)) for a,c in du.terms()],1) for m in words]
    assert all(set(r).issubset(words) for r,q in result)
    den=lcm(*(q for r,q in result))
    return [[r.get(k,0)*(den//q) for k in words] for r,q in result],den

def check():
    initial,du=data()
    mat,d=matrix(leading_rows(initial),du)
    coeff=integer_charpoly(mat)
    f=sp.Poly.from_list([a*d**i for i,a in enumerate(coeff)][::-1],U).primitive()[1]
    K83=f.exquo(sp.Poly((U-1)**37*K8,U))
    g=K83.set_modulus(227)
    assert g.degree()==K83.degree()==83 and g.is_irreducible
    assert sp.Poly(K8,U).is_irreducible
    print("203 rows, spanning bounds 484 and 128. Characteristic factors (U-1)^37 K8 K83.")
    print("K83 irreducible modulo 227; leading coefficient",K83.LC())
    return K83

if __name__=='__main__':check()
