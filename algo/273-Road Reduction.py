import heapq
import sys
input = sys.stdin.readline

N,M=map(int,input().split())

graph=[[] for _ in range(N)]

for i in range(M):
    A,B,C=map(int,input().split())
    #graphの[出発地]に(コスト,行き先,道路の番号)
    graph[A-1].append((C,B-1,i+1))
    graph[B-1].append((C,A-1,i+1))

dist=[float('inf')]*N
dist[0]=0

queue=[(0,0,0)]
use=[0]*N

while queue:
    current_cost,current_node,current_road=heapq.heappop(queue)

    if current_cost>dist[current_node]:
        continue
    
    for cost,next_node,road in graph[current_node]:
        new_cost=current_cost+cost
        if dist[next_node]>new_cost:
            dist[next_node]=new_cost
            heapq.heappush(queue,(new_cost,next_node,road))
            use[next_node]=road

print(*use[1:])
            
