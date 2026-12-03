import heapq
import sys
input = sys.stdin.readline

def dijkstra(start, N, graph):
    dist=[float('inf')]*N
    dist[start]=0
    queue=[[0, start]]
    
    while queue:
        current_cost,current_node=heapq.heappop(queue)
        
        if current_cost>dist[current_node]:
            continue
            
        for cost,next_node in graph[current_node]:
            new_cost=current_cost + cost

            if new_cost<dist[next_node]:
                dist[next_node]=new_cost
                heapq.heappush(queue,[new_cost, next_node])
    return dist

N,M,S,T=map(int,input().split())
graph=[[] for _ in range(N)]
min_root=[float('inf')]*N

for i in range(M):
    A,B=map(int, input().split())
    A,B=A-1,B-1

    if min_root[A]>B:
        min_root[A]=B
        
    graph[A].append([1,B])

for i in range(N):
    b=min_root[i]
    for g in graph[i]:
        if g[1]==b:
            g[0]=0
            break
        
dist=dijkstra(S-1,N,graph)
print(dist[T-1] if dist[T-1]!=float('inf') else -1)
