import random

import pytest

from union_find import UnionFind


def test_basic():
    uf = UnionFind(5)
    assert all(uf.size(i) == 1 for i in range(5))
    uf.union(0, 1)
    uf.union(3, 4)
    assert uf.find(0) == uf.find(1)
    assert uf.find(0) != uf.find(2)
    assert uf.size(1) == 2
    uf.union(1, 4)
    assert uf.size(3) == 4
    assert uf.size(2) == 1


def test_union_same_group_is_noop():
    uf = UnionFind(3)
    uf.union(0, 1)
    uf.union(1, 0)
    uf.union(0, 0)
    assert uf.size(0) == 2


def test_long_chain_no_recursion_error():
    # Union by Size があるので木の高さは O(log N)。再帰が深くならないことを確認
    n = 200_000
    uf = UnionFind(n)
    for i in range(n - 1):
        uf.union(i, i + 1)
    assert uf.size(0) == n


@pytest.mark.parametrize("seed", range(30))
def test_random_vs_naive(seed):
    rng = random.Random(seed)
    n = rng.randint(1, 30)
    uf = UnionFind(n)
    label = list(range(n))  # 愚直: 各要素のグループ番号を全部書き換える
    for _ in range(100):
        x, y = rng.randrange(n), rng.randrange(n)
        if rng.random() < 0.5:
            uf.union(x, y)
            old, new = label[y], label[x]
            label = [new if v == old else v for v in label]
        else:
            assert (uf.find(x) == uf.find(y)) == (label[x] == label[y])
            assert uf.size(x) == label.count(label[x])
