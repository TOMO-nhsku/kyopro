import random

import pytest

from dijkstra import dijkstra

INF = float("inf")


def bellman_ford(start, n, edges):
    dist = [INF] * n
    dist[start] = 0
    for _ in range(n):
        for u, v, c in edges:
            if dist[u] + c < dist[v]:
                dist[v] = dist[u] + c
    return dist


def test_small():
    # 0 -1-> 1 -2-> 2,  0 -5-> 2,  3 は到達不能
    graph = [[(1, 1), (5, 2)], [(2, 2)], [], []]
    assert dijkstra(0, 4, graph) == [0, 1, 3, INF]


def test_single_vertex():
    assert dijkstra(0, 1, [[]]) == [0]


def test_zero_cost_and_multi_edges():
    graph = [[(3, 1), (0, 1)], [(0, 2)], []]
    assert dijkstra(0, 3, graph) == [0, 0, 0]


@pytest.mark.parametrize("seed", range(50))
def test_random_vs_bellman_ford(seed):
    rng = random.Random(seed)
    n = rng.randint(1, 15)
    m = rng.randint(0, 40)
    graph = [[] for _ in range(n)]
    edges = []
    for _ in range(m):
        u, v, c = rng.randrange(n), rng.randrange(n), rng.randint(0, 20)
        graph[u].append((c, v))
        edges.append((u, v, c))
    s = rng.randrange(n)
    assert dijkstra(s, n, graph) == bellman_ford(s, n, edges)
