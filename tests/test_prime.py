import pytest

from prime import prime


def naive_is_prime(n):
    return n >= 2 and all(n % d for d in range(2, n))


@pytest.mark.parametrize("n,expected", [
    (0, False), (1, False), (2, True), (3, True), (4, False),
    (9, False), (25, False), (97, True), (561, False),
    (998244353, True), (10**9 + 7, True), (10**9 + 9, True),
])
def test_known(n, expected):
    assert prime(n) is expected


def test_vs_naive_up_to_2000():
    wrong = [n for n in range(2000) if prime(n) != naive_is_prime(n)]
    assert wrong == []
