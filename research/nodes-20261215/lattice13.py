"""G186. Exhaust the projected lattice and check the elimination by contact."""
from itertools import product, combinations
from sympy import Matrix, diag

Q = diag(1, -1, -1, -1, -1, -1)
A = Matrix([1, -1, -1, -1, 0, 0])
H = Matrix([1, -1, 0, 0, -1, -1])
B = Matrix([1, 0, 0, 0, 0, 0])
K = Matrix([-3, 1, 1, 1, 1, 1])
J = K+6*B+3*(A+H)
assert list(J) == [9, -5, -2, -2, -2, -2]
assert J.dot(Q*(B-Matrix([0,1,0,0,0,0]))) == 4
assert 1+(K+J).dot(Q*J)/2 == 14


def vectors(l):
    for u in range(l+1):
        d = l-u
        for i,j in product(range(d+1), repeat=2):
            D = Matrix([l, -u, -i, i-d, -j, j-d])
            assert A.dot(Q*D) == H.dot(Q*D) == 0
            a,b,c = 2*u-l, 2*i-d, 2*j-d
            p4 = l*l-3*l+4-a*a-b*b-c*c-a
            assert p4 == 4+2*(K+D).dot(Q*D)
            if p4 >= 0 and (l > 3 or p4 == 0):
                assert p4%4 == 0
                yield (a,b,c,p4//4)


def dot(v,w):
    return sum(x*y for x,y in zip(v[:3],w[:3]))


observed = {}
for L, coefficients in [((3,3,3),(1,1,1)), ((3,6),(1,1)),
                        ((3,3),(1,2)), ((3,),(3,))]:
    assert sum(a*b for a,b in zip(L,coefficients)) == 9
    for V in product(*(vectors(l) for l in L)):
        if L == (3,3,3) and list(V) != sorted(V):
            continue
        W = Matrix([1,0,0])-sum((m*Matrix(v[:3]) for m,v in zip(coefficients,V)),
                                Matrix([0,0,0]))
        if not W.is_zero_matrix:
            if coefficients != (1,2) or tuple(W) not in ((0,2,0),(0,0,2)):
                continue
            if dot(tuple(W),V[1]) != -2 or dot(tuple(W),V[0]) != 0:
                continue
        M = Matrix([v[:3] for v in V]+([tuple(W)] if not W.is_zero_matrix else []))
        if M.rank() != M.rows:
            continue
        pairs = list(combinations(range(len(V)),2))
        I = tuple(sorted((L[i]*L[j]-dot(V[i],V[j]))//2 for i,j in pairs))
        key = L, int(not W.is_zero_matrix), tuple(v[3] for v in V), I
        observed[key] = observed.get(key,0)+1
        if L == (3,3,3):
            assert I[0] < I[1]
        if L == (3,6) and V[1][3] == 3:
            assert I[0] > 2*V[1][3]+1
assert observed == {
    ((3,3,3),0,(0,0,0),(4,6,6)): 4,
    ((3,6),0,(0,3),(12,)): 4,
    ((3,6),0,(0,5),(10,)): 4,
    ((3,3),1,(0,0),(6,)): 4,
}
for key,count in observed.items():
    print(key,"labelings",count)
