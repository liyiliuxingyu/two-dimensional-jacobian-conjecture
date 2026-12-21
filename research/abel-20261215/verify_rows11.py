"""G154. Verify an explicit polynomial identity over F_41 using only Python.
No matrices, native code, output from the solver, or imports of earlier scripts
are required beyond the short coefficient files power<s>.rows.
"""
from pathlib import Path
from hashlib import sha256
from collections import defaultdict
from math import prod
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
P = 41
HERE = Path(__file__).resolve().parent
ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ_@+-!"


def add(*terms):
    """Linear combination of polynomials, with integer coefficients."""
    out = defaultdict(int)
    for scale, poly in terms:
        for key, x in poly.items():
            out[key] += scale*x
    return {k: x % P for k,x in out.items() if x % P}


def multiply(f, g):
    out = defaultdict(int)
    for k,x in f.items():
        for u,y in g.items():
            out[k+u] += x*y
    return {k: x % P for k,x in out.items() if x % P}


def series(f, g, degree):
    return [add(*[(1,multiply(f[j],g[i-j])) for j in range(i+1)
                   if j<len(f) and i-j<len(g)]) for i in range(degree+1)]


def equations(s, steps):
    # Inverse coordinates H, V, G of A65. No generator imports.
    b = [{} for _ in range(12)]
    for i in range(2,s+1):
        b[11-i] = {steps[s-i]: 1}
    h,e = {steps[-2]: 1}, {steps[-1]: 1}
    b[11] = {steps[-2]: P-1}
    square = series(b,b,22)
    g = square.copy()
    for i in range(12):
        g[i+11] = add((1,g[i+11]),(1,multiply(h,b[i])))
    g[21] = add((1,g[21]),(-2*pow(3,-1,P),e))
    second = square.copy()
    for i in range(12):
        second[i+11] = add((1,second[i+11]),(2,multiply(h,b[i])))
    second[21] = add((1,second[21]),(-4,e))
    L = series(square,second,44)
    V = [{0:1}]
    for j in range(1,23):
        gv = add(*[(1,multiply(g[k],V[j-k])) for k in range(1,j+1)])
        vv = add(*[(1,multiply(V[k],V[j-k])) for k in range(1,j)])
        V.append(add((pow(2*j,-1,P),add((6,gv),(-3,L[j]),(-j,vv)))))
    c = add((-pow(12,-1,P),multiply(h,V[20])))
    lam = add((pow(12,-1,P),multiply(e,V[20])))
    for i in range(12):
        L[31+i] = add((1,L[31+i]),(8,multiply(c,b[i])))
    L[41] = add((1,L[41]),(-16,lam))
    H = [add((2,g[j]),(-2*j*pow(3,-1,P),V[j])) for j in range(23)]
    h2 = multiply(h,h)
    eq = {21:H[21],22:add((1,H[22]),(-1,h2))}
    V[21],V[22] = add((-4,e)),add((-1,h2))
    H[21],H[22] = {},h2
    diff = [add((1,f),(-1,vh)) for f,vh in zip(L,series(V,H,44))]
    assert all(not diff[i] for i in [*range(21),41,42,43,44])
    eq.update({j:diff[j] for j in range(23,41)})
    return eq


def verify(s, path=None):
    D = {7:56,8:66,9:76}[s]
    W = [*range(11-s,10),11,21]
    num = [1]+[0]*D
    for t in W:
        for i in range(t,D+1):
            num[i] += num[i-t]
    expected = sum(num[D-t] for t in range(21,41))
    assert D%W[0] == 0
    radix = [D//w+1 for w in W]
    step = [prod(radix[:i]) for i in range(len(W))]
    def degree(key):
        assert 0<=key<prod(radix)
        return sum(w*(key//v % a) for w,v,a in zip(W,step,radix))

    # Decreasing variable index, increasing exponent: ascending mixed radix.
    def plain(j, d):
        if j == 0:
            if not d:
                yield 0
            return
        for a in range(d//W[j]+1):
            for tail in plain(j-1,d-W[j]*a):
                yield tail+a*step[j]

    eq=equations(s,step)
    for t,f in eq.items():
        assert all(degree(key)==t for key in f)
    print("terms",sum(map(len,eq.values())),"columns",num[D])
    path=path or HERE/f"power{s}.rows"
    text=path.read_bytes()
    chars="".join(text.decode("ascii").splitlines())
    assert len(chars)==expected
    coeffs=[ALPHABET.index(ch) for ch in chars]
    bases=[list(plain(s,j)) for j in range(D-20)]
    result=defaultdict(int)
    i=used=products=0
    for d in range(0,D+1,W[0]):
        power=(D-d)//W[0]
        for t in range(21,min(d,40)+1):
            terms=list(eq[t].items())
            for base in bases[d-t]:
                factor=coeffs[i]
                i+=1
                if factor:
                    used+=1
                    products+=len(terms)
                    shift=base+power
                    for mon,c in terms:
                        result[mon+shift] += factor*c
    assert len(coeffs)==i==expected
    reduced={key: a%P for key,a in result.items() if a%P}
    assert reduced=={D//W[0]:1}, (s,len(reduced),list(reduced.items())[:3])
    print("s",s,"D",D,"rows",i,"used",used,"term products",products,
          "sum = b_%d^%d"%(s,D//W[0]),flush=True)
    print("sha256",sha256(text).hexdigest(),flush=True)


if __name__=="__main__":
    for arg in sys.argv[1:] or ["7","8","9"]:
        verify(int(arg))
