"""B6-20. Separate 704 leading coefficients using the earlier rational balls."""
from fractions import Fraction as Q
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable Python assertions.")

ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / "research/slices-20261214"))
import review12 as old


def check():
    old.bounds()
    rows = (ROOT / "research/contact-20261214/seeds.txt").read_text(
        encoding="utf-8").splitlines()
    assert len(rows) == 88
    # At delta=0, use a smaller ball. The full Lipschitz bound remains valid.
    rho = Q(1, 10**20)
    assert rho < Q(1, 10**11) and Q(1, 10**30) < (1-Q(1,8))*rho
    err = 160*rho + Q(25, 72)*3**32*rho*rho
    assert err < Q(2, 10**9)
    centers, lead = [], []
    for row in rows:
        p, mat = old.propose(row)  # Proposals only. Acceptance uses integers.
        old.certify(p, mat)
        coeffs = old.jet(p, True)[0]
        centers.append(abs(Q(p[0], old.D)))
        lead.append(abs(Q(coeffs[12], old.L)))
    centers.sort()
    lead.sort()
    assert min(y-x for x, y in zip(centers, centers[1:])) > Q(1, 10**4)
    sep = min(y-x for x, y in zip(lead, lead[1:]))
    assert lead[0] > Q(1, 10**7)
    assert sep > Q(14, 10**9)
    assert sep - 2*err > Q(1, 10**8)
    assert set((-31*i) % 8 for i in range(8)) == set(range(8))
    print("B6-20: 88 real centers; absolute C13 gaps > 1/10^8.")
    print("B6-20: 704 distinct signed/complex coefficients after eighth roots.")
    print("B6-20: this checks the seeds, not the moving curves or topology.")


if __name__ == "__main__":
    check()
