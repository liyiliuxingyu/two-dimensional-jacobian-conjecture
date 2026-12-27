"""Heuristic exploration only. Use verify_m2.py on the frozen seeds."""
import numpy as np

weights = np.arange(2, 13)
indices = np.arange(19, 30)[:, None] - weights


def evaluate(x):
    raw = np.zeros((len(x), 30))
    der = np.zeros_like(raw)
    for j, coefficient in enumerate([1., -.9, .375, -.0625]):
        w = (9 - 4*j) / 6
        f = np.zeros_like(raw)
        f[:, 0] = coefficient
        for k in range(2, 30 - 8*j):
            d = min(12, k)
            f[:, k] = np.sum((w*weights[:d-1]/k-1)*x[:, :d-1] *
                             f[:, k-d:k-1][:, ::-1], axis=1)
        der[:, 8*j:] += w*f[:, :30-8*j]
        raw[:, 8*j:] += f[:, :30-8*j]
    # raw stores shifted (1+A)^(w-1). Multiply once more by 1+A.
    return raw[:, 19:] + (raw[:, indices] * x[:, None, :]).sum(2), der[:, indices]


def search():
    rng = np.random.default_rng(13687)
    seen = set()
    for _ in range(120):
        x = rng.normal(size=(256, 11)) * rng.uniform(.05, .8, (256, 1))
        for _ in range(45):
            r, j = evaluate(x)
            try:
                delta = np.linalg.solve(j, r[..., None])[..., 0]
            except np.linalg.LinAlgError:
                break
            done = ((np.max(abs(delta), axis=1) < 1e-8) & (abs(x[:, 1]) > 1e-4)
                    & (np.max(abs(x), axis=1) < 5) & (np.max(abs(r), axis=1) < 1e-9))
            for row in x[done]:
                key = round(abs(row[0]), 6)
                if key not in seen:
                    print(*(format(float(v), ".16g") for v in row), flush=True)
                    seen.add(key)
            x = (x - delta)[~done]
            x = x[np.max(abs(x), axis=1) < 30]
            if not len(x):
                break


if __name__ == "__main__":
    search()
