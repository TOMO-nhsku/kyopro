import operator
import random
from functools import reduce

import pytest

from segtree import SegTree

INF = float("inf")

# (名前, op, e, 値の生成)
MONOIDS = [
    ("sum", operator.add, 0, lambda r: r.randint(-100, 100)),
    ("min", min, INF, lambda r: r.randint(-100, 100)),
    ("max", max, -INF, lambda r: r.randint(-100, 100)),
    ("xor", operator.xor, 0, lambda r: r.randint(0, 255)),
    # 非可換: 左右の順序を取り違えると落ちる
    ("concat", operator.add, "", lambda r: r.choice("abc")),
]


def naive_prod(op, e, a, l, r):
    return reduce(op, a[l:r], e)


def test_example():
    st = SegTree(operator.add, 0, [5, 3, 7, 9, 6, 4, 1, 2])
    assert st.prod(0, 8) == 37
    assert st.prod(2, 5) == 22
    assert st.prod(3, 3) == 0
    assert st.all_prod() == 37
    st.set(3, 0)
    assert st.get(3) == 0
    assert st.prod(2, 5) == 13
    assert st.all_prod() == 28


def test_size_one():
    st = SegTree(operator.add, 0, [42])
    assert st.prod(0, 1) == 42
    st.set(0, 7)
    assert st.all_prod() == 7


@pytest.mark.parametrize("name,op,e,gen", MONOIDS, ids=[m[0] for m in MONOIDS])
@pytest.mark.parametrize("seed", range(10))
def test_random_vs_naive(name, op, e, gen, seed):
    rng = random.Random(seed)
    n = rng.randint(1, 40)  # 2 のべきでない長さも含む
    a = [gen(rng) for _ in range(n)]
    st = SegTree(op, e, a)
    for _ in range(200):
        t = rng.randrange(3)
        if t == 0:
            p = rng.randrange(n)
            a[p] = gen(rng)
            st.set(p, a[p])
        elif t == 1:
            p = rng.randrange(n)
            assert st.get(p) == a[p]
        else:
            l = rng.randint(0, n)
            r = rng.randint(l, n)
            assert st.prod(l, r) == naive_prod(op, e, a, l, r), (l, r)
        assert st.all_prod() == naive_prod(op, e, a, 0, n)


# ---- max_right（未実装。実装したら通るはず）----

def naive_max_right(op, e, a, l, f):
    r = l
    sm = e
    while r < len(a) and f(op(sm, a[r])):
        sm = op(sm, a[r])
        r += 1
    return r


def test_max_right_example(time_limit):
    a = [5, 3, 7, 9, 6, 4, 1, 2]
    st = SegTree(operator.add, 0, a)
    with time_limit(1):
        assert st.max_right(0, lambda s: s <= 15) == 3   # 5+3+7=15
        assert st.max_right(0, lambda s: s < 15) == 2
        assert st.max_right(3, lambda s: s <= 100) == 8  # 末尾まで True
        assert st.max_right(0, lambda s: s <= 4) == 0    # 最初から False
        assert st.max_right(8, lambda s: s <= 0) == 8    # l == n


def test_max_right_random_sum(time_limit):
    with time_limit(1):
        for seed in range(20):
            rng = random.Random(seed)
            n = rng.randint(1, 40)
            a = [rng.randint(0, 10) for _ in range(n)]  # 非負なので s <= K は単調
            st = SegTree(operator.add, 0, a)
            for _ in range(50):
                l = rng.randint(0, n)
                k = rng.randint(0, 60)
                f = lambda s, k=k: s <= k
                exp = naive_max_right(operator.add, 0, a, l, f)
                assert st.max_right(l, f) == exp, (seed, a, l, k)


def test_max_right_random_min(time_limit):
    # 「区間 min >= x」となる最大の r（＝ l 以降で最初に x 未満が現れる位置）
    with time_limit(1):
        for seed in range(20):
            rng = random.Random(seed)
            n = rng.randint(1, 40)
            a = [rng.randint(0, 20) for _ in range(n)]
            st = SegTree(min, INF, a)
            for _ in range(50):
                l = rng.randint(0, n)
                x = rng.randint(0, 21)
                f = lambda m, x=x: m >= x
                exp = naive_max_right(min, INF, a, l, f)
                assert st.max_right(l, f) == exp, (seed, a, l, x)
