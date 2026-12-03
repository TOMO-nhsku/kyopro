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
            new_cost=current_cost*10 + cost

            if new_cost<dist[next_node]:
                dist[next_node]=new_cost
                heapq.heappush(queue,[new_cost, next_node])
    return dist

N,M=map(int,input().split())
graph=[[] for _ in range(N)]

for i in range(M):
    A,B,C=map(int, input().split())
    A,B=A-1,B-1
    graph[A].append([C,B])
    graph[B].append([C,A])
        
dist=dijkstra(0,N,graph)

for i in range(1,N):
    print(dist[i]%998244353)
