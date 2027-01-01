from fractions import Fraction as F
from itertools import product


def parity_laws(k, odd):
    return [v for v in product((0, 1), repeat=k) if sum(v) % 2 == odd]


def mean_word(words):
    return [F(sum(col), len(words)) for col in zip(*words)]


def reachable(ds):
    lo = hi = F(0)
    for p in ds:
        lo, hi = max(0, lo-p, p-hi), 1-max(0, lo-(1-p), (1-p)-hi)
    return lo, hi


def main():
    for k in range(1, 7):
        for ds in product([F(i, 6) for i in range(4)], repeat=k):
            s = sum(ds)
            assert reachable(ds) == (max(0, 2*max(ds)-s), min(1, s))
    assert mean_word([w for w in parity_laws(4, 1) if sum(w)==1]) == [F(1,4)]*4
    assert mean_word([(0,)*4]*3+[(1,)*4]) == [F(1,4)]*4
    assert min(map(sum, parity_laws(3, 1))) == 1
    assert reachable([F(1,5)]*3)[1] == F(3,5)
    print("Path intervals and endpoint couplings verified")


if __name__ == "__main__":
    main()
