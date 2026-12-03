import random

import pytest

from sieve import segment_sieve, sieve_of_eratosthenes


def naive_is_prime(n):
    return n >= 2 and all(n % d for d in range(2, int(n**0.5) + 1))


@pytest.mark.parametrize("n,expected", [
    (2, [False, False, True]),
    (4, [False, False, True, True, False]),
    (10, [False, False, True, True, False, True, False, True, False, False, False]),
])
def test_sieve_known(n, expected):
    assert sieve_of_eratosthenes(n) == expected


def test_sieve_vs_naive():
    wrong = []
    for n in range(2, 300):
        got = sieve_of_eratosthenes(n)
        exp = [naive_is_prime(i) for i in range(n + 1)]
        if got != exp:
            wrong.append(n)
    assert wrong == []


def test_sieve_large():
    n = 10**6
    p = sieve_of_eratosthenes(n)
    assert sum(p) == 78498  # 10^6 以下の素数の個数


@pytest.mark.parametrize("a,b", [(2, 30), (10, 30), (90, 110), (100, 121)])
def test_segment_sieve_known(a, b, capsys):
    got = segment_sieve(a, b)
    assert got == [naive_is_prime(x) for x in range(a, b + 1)]


@pytest.mark.parametrize("seed", range(30))
def test_segment_sieve_random(seed, capsys):
    rng = random.Random(seed)
    a = rng.randint(2, 2000)
    b = a + rng.randint(0, 200)
    got = segment_sieve(a, b)
    assert got == [naive_is_prime(x) for x in range(a, b + 1)]


def test_segment_sieve_prints_nothing(capsys):
    # ライブラリ関数が標準出力に書くと提出時に WA になる
    segment_sieve(10, 30)
    assert capsys.readouterr().out == ""
