import heapq
import sys
input = sys.stdin.readline

N,M=map(int,input().split())
A=list(map(int,input().split()))

def dijkstra(start, N, graph):
    """
    ダイクストラ法を用いて、始点から各頂点への最短距離を求める
    :param start: 始点のノード番号 (0-indexed)
    :param N: 頂点の総数
    :param graph: graph[u] = [(cost, v), ...] の形式の隣接リスト
    :return: 始点から各頂点への最短距離のリスト
    """
    # 距離配列を無限大で初期化
    dist = [float('inf')] * N
    dist[start] = A[0] #0→A[0]
    
    # キューには (現在の最短距離, 現在のノード) を入れる
    queue = [(A[0], start)] #0→A[0]
    
    while queue:
        current_cost, current_node = heapq.heappop(queue)
        
        # 【重要】取り出した距離が、すでに記録されている最短距離より大きい場合はスキップ
        # これがないと計算量が爆発しTLEになります
        if current_cost > dist[current_node]:
            continue
            
        # 現在のノードから繋がるすべての隣接ノードを探索
        for cost, next_node in graph[current_node]:
            new_cost = current_cost + cost +A[next_node]#+A[next_node]
            
            # より短い経路が見つかった場合のみ更新し、キューに追加する
            if new_cost < dist[next_node]:
                dist[next_node] = new_cost
                heapq.heappush(queue, (new_cost, next_node))

    return dist

graph = [[] for _ in range(N)]

for i in range(M):
    U, V, B = map(int, input().split())
    #graph[現在地].append((コスト, 行き先)) の形で辺を張る
    graph[U-1].append((B,V-1))
    graph[V-1].append((B,U-1))

dist = dijkstra(0, N, graph)
print(*dist[1:])
#nodeの重みをどうしようか
