import math
import random

import pytest

from binom import cmb, make_tables

MODS = [998244353, 10**9 + 7]


@pytest.mark.parametrize("mod", MODS)
def test_small_all(mod):
    n_max = 60
    fac, ifac = make_tables(mod, n_max)
    for n in range(n_max + 1):
        for k in range(n + 1):
            assert cmb(n, k, mod, fac, ifac) == math.comb(n, k) % mod, (n, k)


@pytest.mark.parametrize("mod", MODS)
def test_random_large(mod):
    rng = random.Random(0)
    n_max = 10**5
    fac, ifac = make_tables(mod, n_max)
    for _ in range(200):
        n = rng.randint(0, n_max)
        k = rng.randint(0, n)
        assert cmb(n, k, mod, fac, ifac) == math.comb(n, k) % mod, (n, k)


def test_factorial_tables():
    mod = 998244353
    fac, ifac = make_tables(mod, 1000)
    for i in range(1001):
        assert fac[i] == math.factorial(i) % mod
        assert fac[i] * ifac[i] % mod == 1


def test_make_tables_n_less_than_2():
    mod = 998244353
    fac, ifac = make_tables(mod, 1)
    assert cmb(1, 0, mod, fac, ifac) == 1
    assert cmb(1, 1, mod, fac, ifac) == 1


# 以下は「範囲外なら 0 を返す」という一般的な仕様を仮定したテスト
@pytest.mark.parametrize("n,k", [(3, 5), (3, -1), (0, 1)])
def test_out_of_range_returns_zero(n, k):
    mod = 998244353
    fac, ifac = make_tables(mod, 10)
    assert cmb(n, k, mod, fac, ifac) == 0
