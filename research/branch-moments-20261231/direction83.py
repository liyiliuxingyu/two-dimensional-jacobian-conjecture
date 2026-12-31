"""G5316-17. Independent bases for the three lattices on the cusp family."""
from math import gcd


def weights(j, stride, blocks):
    # Count start+stride*u (0 <= u < length) at once for many blocks.
    assert gcd(j, stride) == 1
    inv = pow(stride, -1, j)
    diff = [0]*(j+1)
    floor_sum = 0
    for start, length in blocks:
        assert length >= 0
        full, rest = divmod(length, j)
        floor_sum += full
        left = start*inv % j
        right = left+rest
        diff[left] += 1
        if right >= j:
            right -= j
            floor_sum += 1
        diff[right] -= 1
    counts = [0]*j
    for a in range(j):
        floor_sum += diff[a]
        counts[a*stride % j] = floor_sum
    return counts


def case(p, s, j, verbose=False):
    assert p % j == 0 and gcd(j, s) == 1
    k, n, delta = p//j, 2*p-1, p-1
    g = gcd(s, n)
    b, d, e = (p-1)*g, (p-1)*k*s, (p+1)*s
    c = (e-1) % j
    # The original curve is monic in z, with base v.
    nu = weights(j, e, ((h+e, n*h//s) for h in range(s*(p-1))))
    # The graph uses base t, one block per pair of residues.
    graph = [0]*j
    for i in range(s):
        for u in range(p):
            correction = (p-1)*(p-2)//2-max(0, 2*u-p-1)
            graph[(i-s*u) % j] += (p-1)*((n*i+s*u)//(p*s))+correction
    # Only the first coordinate on the thick axis.
    lam = weights(j, -e, ((h+s*q, n*(p-2*q)-p)
                          for h in range(s) for q in range((p+1)//2)))
    if p <= 5 and s <= 6:
        raw = [0]*j
        for h in range(s*(p-1)):
            for u in range(1, n*h//s+1):
                raw[(h+e*u) % j] += 1
        assert raw == nu
    assert 2*nu[0] == (2*delta-1)*(d-k)+b-1
    wrong, asymmetric = 0, 0
    for a in range(j):
        left, right = lam[(c-a) % j], lam[(c+a) % j]
        gain = nu[a]-graph[a]
        assert gain == (d-e*k)*delta+left
        offset = a-b*((a*(n//g)) % j)
        assert j*(nu[a]-nu[0]) == offset
        assert j*(graph[a]-graph[0]+left-lam[c]) == offset
        disc = d-b+b*int(a != 0)+graph[a]+graph[-a]
        assert disc == 2*k*(e-1)*delta+k-int(a == 0)-left-right
        assert left+right <= 2*k*(e-1)*delta+k-d-(b-1)*int(a == 0)
        wrong += int(left != right)
        asymmetric += int(graph[a] != graph[-a])
    if verbose:
        print('p,s,j =', p, s, j, 'c,d,b =', c, d, b)
        print('lambda', lam, 'nu', nu, 'graph', graph,
              'gain', [x-y for x, y in zip(nu, graph)])
    return j, wrong, asymmetric


def main():
    for triple in [(3, 2, 3), (5, 3, 5), (6, 5, 6), (8, 9, 4)]:
        case(*triple, verbose=True)
    total = tested = wrong = asym = 0
    for p in range(2, 41):
        for s in range(1, 46):
            for j in range(1, p+1):
                if p % j or gcd(j, s) != 1:
                    continue
                size, diff, asymmetry = case(p, s, j)
                total += 1
                tested += size
                wrong += diff
                asym += asymmetry
    print('triples', total, 'characters', tested)
    print('wrong sign changes gain', wrong, 'graph asymmetry', asym)
    assert wrong > 0 and asym > 0
    print('all integer comparisons passed')


if __name__ == '__main__':
    main()
