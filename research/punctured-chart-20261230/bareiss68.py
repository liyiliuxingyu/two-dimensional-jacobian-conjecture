"""G4094. A second certificate using only exact integer arithmetic.
The arrays are in increasing powers of t (rows) and h (columns).
No CAS, numerical root finding, or calls to the symbolic eliminator.
"""
from math import comb

M1 = [
    [-20, -80, 445, 2050, 1375, -1250],
    [160, 1180, 3100, 6370, 16450, 23500],
    [460, -7922, -121070, -463892, -672740, -376400],
    [-9960, 39186, 1034400, 4209966, 6302280, 3386880],
    [48960, -152424, -4405716, -18184392, -28284336, -15938208],
    [-118800, 375408, 10437120, 43243200, 69037920, 40450752],
    [149040, -474336, -13145328, -55077408, -89719488, -53747712],
    [-77760, 225504, 6858432, 29603232, 49548672, 30233088]
]
M2 = [
    [-20, -200, -635, -680, 25, 250],
    [160, 2518, 3910, -44582, -164450, -150500],
    [580, 1246, 76546, 856216, 2720416, 2561080],
    [-10440, -155664, -1114272, -6469416, -18747072, -18034992],
    [43560, 950904, 6095448, 26660016, 69560208, 66902112],
    [-77760, -2537568, -16860096, -63972288, -148658976, -138801600],
    [51840, 3208896, 23473152, 84494016, 176452992, 155364480],
    [0, -1555200, -13063680, -47589120, -92378880, -75582720]
]


def evaluate(poly, h):
    y = 0
    for c in reversed(poly):
        y = h*y+c
    return y


def matrix(h):
    result = []
    for table in (M1,M2):
        vector = [evaluate(row,h) for row in reversed(table)]
        for i in range(7):
            result.append([0]*i+vector+[0]*(6-i))
    return result


def determinant(a):
    previous, sign, n = 1, 1, len(a)
    for i in range(n-1):
        if a[i][i] == 0:
            row = next((r for r in range(i+1,n) if a[r][i]),None)
            if row is None:
                return 0
            a[i],a[row] = a[row],a[i]
            sign *= -1
        pivot = a[i][i]
        for r in range(i+1,n):
            for j in range(i+1,n):
                value = a[r][j]*pivot-a[r][i]*a[i][j]
                a[r][j], rem = divmod(value, previous)
                assert rem == 0
            a[r][i] = 0
        previous = pivot
    return sign*a[-1][-1]


def first_differences(samples):
    while samples:
        yield samples[0]
        samples = [b-a for a,b in zip(samples,samples[1:])]


def main():
    assert all(len(table)==8 and all(len(row)==6 for row in table) for table in (M1,M2))
    # 14 rows, entries of degree <=5. Prove positivity in the binomial basis.
    bound = 14*5
    samples = [determinant(matrix(5+i)) for i in range(bound+1)]
    diffs = list(first_differences(samples))
    assert all(x>0 for x in diffs[:67]) and diffs[67:] == [0]*4
    for k in range(bound+1):
        assert sum(x*comb(k,j) for j,x in enumerate(diffs)) == samples[k]
    assert determinant(matrix(2)) == 0
    print("matrix size 14, degree bound",bound,"samples",len(samples))
    print("orders 0..66 strictly positive; orders 67..70 zero")
    print("Res(5), Res(75):",samples[0],samples[-1])
    print("difference order 66:",diffs[66])


if __name__ == "__main__":
    main()
