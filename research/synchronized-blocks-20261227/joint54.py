"""Small solvable factors, repeated cyclic lifts and composite height periods."""
from itertools import product
from math import factorial, gcd, lcm, prod
from flint import fmpz_mat
from sympy import Matrix, ZZ
from sympy.combinatorics import Permutation, PermutationGroup
from sympy.matrices.normalforms import smith_normal_form


def divisors(n):
    return [a for a in range(1,n+1) if n%a==0]


def closed(d,types):
    return prod(lcm(*(b for a,b in types if a%e==0))**
                sum(gcd(e,j)==1 for j in range(1,e+1)) for e in divisors(d))


def lattice(d,types):
    rows = [(a,b,r) for a,b in types for r in range(a)]
    mat = [[int(k%a==r) for k in range(d)]+
           [b*int(i==j) for j in range(len(rows))]
           for i,(a,b,r) in enumerate(rows)]
    form = fmpz_mat(mat).snf()
    den = prod(int(form[i,i]) for i in range(len(rows)))
    if d<=12:
        assert den == abs(prod(smith_normal_form(Matrix(mat),domain=ZZ).diagonal()))
    return prod(b for a,b,r in rows)//den


def compare_all(d,types):
    rows = [(a,b,r) for a,b in types for r in range(a)]
    image = set()
    for x in product(range(lcm(*(b for a,b in types))),repeat=d):
        image.add(tuple(sum(x[r::a])%b for a,b,r in rows))
    assert len(image)==closed(d,types)==lattice(d,types)
    # Check pair conditions on all assignments, including inconsistent ones.
    off = [sum(a for a,b in types[:i]) for i in range(len(types))]
    def compatible(y):
        for i,(a,b) in enumerate(types):
            for j,(A,B) in enumerate(types[:i]):
                c,g = gcd(a,A),gcd(b,B)
                for r in range(c):
                    if (sum(y[off[i]+r:off[i]+a:c])-sum(y[off[j]+r:off[j]+A:c]))%g:
                        return False
        return True
    total=0
    for y in product(*(range(b) for a,b,r in rows)):
        assert (y in image)==compatible(y)
        total+=1
    print("all assignments",d,types,total,"compatible",len(image))


def groups(d,models,derive=False,check_single=False):
    # Each non-abelian row uses t cycles sharing one letter and fresh letters
    # elsewhere. A single positive turn is used in the F-coordinate.
    gens=[[] for _ in range(d)]
    types,parts=[],[]
    derived=1
    for t,E,sizes in models:
        a=d//t
        assert t*a==d
        n=1+t*(E-1) if t>1 else 1
        L=lcm(*sizes)
        b=lcm(L,2 if t>1 and E%2==0 else 1)
        types.append((a,b))
        if t>1:
            derived*=(L**(n-1)*factorial(n)//2)**a
        for r in range(a):
            for j,h in enumerate(sizes):
                base=len(gens[0])
                parts.append((len(types)-1,r,j,base,n*h))
                for k,row in enumerate(gens):
                    if k%a!=r:
                        row.extend(range(base,base+n*h))
                        continue
                    first=1+(k//a)*(E-1)
                    cycle=[0]+(list(range(first,first+E-1)) if t>1 else [])
                    perm=dict(zip(cycle,cycle[1:]+cycle[:1]))
                    for i in range(n):
                        step=int(i==cycle[-1])
                        row.extend(base+h*perm.get(i,i)+(x+step)%h for x in range(h))
    G=PermutationGroup([Permutation(g) for g in gens])
    order=G.order()
    C=closed(d,types)
    assert order==derived*C and lattice(d,types)==C
    if derive:
        assert G.derived_subgroup().order()==derived
    print("permutations",d,"letters",G.degree,"order",order,"derived",derived,
          "abelian",C,"direct-derived",derive,flush=True)
    if check_single:
        seen=set()
        for i,r,j,base,length in parts:
            if (i,j) in seen:
                continue
            seen.add((i,j))
            # Project onto the complement, compute its order independently.
            inds=[k for k in range(G.degree) if not base<=k<base+length]
            idx={v:k for k,v in enumerate(inds)}
            target=PermutationGroup([Permutation([idx[g[k]] for k in inds]) for g in gens])
            actual=order//target.order()
            t,E,sizes=models[i]
            n=1+t*(E-1) if t>1 else 1
            b=types[i][1]
            h=gcd(b,lcm(*(v for q,(a,v) in enumerate(types) if q!=i)))
            L=lcm(*sizes)
            if len(sizes)>1:
                D=lcm(*(v for q,v in enumerate(sizes) if q!=j))
                predicted=(L//D)**(n-1)*(b//lcm(D,h,2 if E%2==0 else 1))
            else:
                Q=1 if t==1 else L**(n-1)*factorial(n)//2
                predicted=Q*(b//h)
            assert actual==predicted
            print("single",i,j,actual,flush=True)


def main():
    for d,t in [(4,[(2,4),(4,2),(1,4)]),(6,[(2,2),(3,2),(1,4)]),
                (6,[(2,3),(3,3),(1,3)]),(4,[(1,6),(2,2),(2,3)])]:
        compare_all(d,t)
    count=0
    for d in range(1,49):
        for seed in range(3):
            types=[(a,1+((d+7*a+seed*5)%12)) for a in divisors(d) if (a+seed)%4!=3]
            types.append((1,2**seed*3))
            assert closed(d,types)==lattice(d,types)
            count+=1
    print("independent Smith comparisons",count)
    assert lattice(6,[(2,12),(3,18)])==12**2*18**3//6==closed(6,[(2,12),(3,18)])
    groups(6,[(2,2,(3,)),(3,2,(2,))],derive=True,check_single=True)
    groups(6,[(2,2,(3,)),(3,2,(1,)),(2,3,(1,)),(1,1,(2,))])
    groups(4,[(2,2,(3,9)),(4,2,(1,))],check_single=True)
    groups(6,[(2,2,(1,)),(3,2,(1,)),(6,2,(1,))])
    groups(5,[(5,2,(2,)),(1,1,(2,))],derive=True)
    groups(6,[(2,2,(2,)),(3,2,(3,)),(6,2,(1,))])
    print("Abstract permutation checks only.")


if __name__=="__main__":
    main()
