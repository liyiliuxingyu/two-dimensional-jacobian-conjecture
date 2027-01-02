"""Run from the repository root, with the same optional root argument as companions.py."""
from companions import R, bx, jets, odd, odds

x, _, _ = odd.series_data()
c8 = sum(h * jets.polynomial_power(R(9-4*i, 6), x[::-1], 17-4*i)[17-4*i]
         for i, h in enumerate(jets.HEIGHT))
bound = odd.evaluate(c8, odds)
assert bx(R(29, 10000)).hi < bound.lo < bound.hi < bx(R(30, 10000)).lo
print("K31 eighth coefficient is in (0.0029, 0.0030).")
