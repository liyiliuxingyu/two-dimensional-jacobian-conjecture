"""Replay the 3/5 marked-node checkpoint. Add --rebuild-braids to redo all nine lassos."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parent

def run(*args):
    subprocess.run([sys.executable, '-B', *map(str, args)], cwd=ROOT, check=True)


def weaker_relations_example():
    def cycle(*letters):
        p = list(range(7))
        for i, j in zip(letters, letters[1:] + letters[:1]):
            p[i] = j
        return tuple(p)

    def word(*permutations):
        p = tuple(range(7))
        for q in permutations:
            p = tuple(p[i] for i in q)
        return p

    b, u, d = cycle(1, 2, 3), cycle(1, 3, 4), cycle(4, 5, 6)
    assert word(b, u, b) == word(u, b, u) == word(cycle(1, 3), cycle(2, 4))
    assert word(d, u, d, u, d) == word(u, d, u, d, u) == word(cycle(1, 5), cycle(3, 6))
    assert word(b, u) != word(u, b)
    assert all(b[i] == i or d[i] == i for i in range(7))
    print('Verified the three-cycle counterexample to the weaker support test.', flush=True)


def rebuild():
    original = json.loads((ROOT / 'finite_a35/exact-3_5.json').read_text())
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / 'recomputed.json'
        args = ['finite_family_exceptions/certify_family_lassos.py', '--a', '3/5',
                '--radius', '1/40', '--compare', 'finite_extra_probe/probe-3_5.json',
                '--output', out]
        for row in original['lassos']:
            args.extend(['--lasso', row['name'] + ':' + ','.join(row['center'])])
        run(*args)
        assert json.loads(out.read_text()) == original
        print('Rebuilt the full 5115-piece certificate and matched every field.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rebuild-braids', action='store_true')
    options = parser.parse_args()
    run('verify_A35_node_transport.py', '.')
    run('verify_A35_artin.py', '.')
    weaker_relations_example()
    if options.rebuild_braids:
        rebuild()
