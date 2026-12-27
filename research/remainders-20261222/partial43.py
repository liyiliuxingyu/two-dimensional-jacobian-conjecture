"""G1557. Unbounded local heights, exact first nonintegral index."""
from fractions import Fraction
from pathlib import Path
import sys

previous = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(previous / name) for name in ("traces-20261222", "heights-20261222")]
from crosscheck42 import back, okay
from forward42 import valid
from roots42 import possible
from limit41 import chains, permitted


def forward_match(m, B, a, edges):
    if m*a % B or not permitted(B, m, edges) or not possible(B, edges):
        return False
    level = Fraction(m-B, B)
    return valid(B, edges, 3, 2, level)


def candidates(m):
    result = []
    for B in range(10, m-1):
        left = sorted((a, e) for a, e in chains(B) if forward_match(m, B, a, e))
        right = sorted((a, e) for a, e in back(B, 0) if not a*m % B
                       and okay(B, (a, e), 3, 2, m, True))
        assert left == right, (B, m, set(left) ^ set(right))
        print("m", m, "B", B, "chains", len(chains(B)), "back", len(back(B, 0)),
              "matched", len(right))
        for a, e in right:
            print(B, a, e)
            result.append((B, a, e))
    return result


if __name__ == "__main__":
    assert candidates(16) == [(12, 36, ((3, 4, 1, 3, (9,)),)),
                              (13, 117, ((3, 13, 1, 4, (5, 4)),))]
    assert candidates(17) == []
    rows = candidates(18)
    print("m=18 local rows for further analysis", len(rows))
