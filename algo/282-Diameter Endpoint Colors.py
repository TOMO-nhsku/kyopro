from collections import deque
N=int(input())

graph=[[] for _ in range(N)]

for _ in range(N-1):
    u,v=map(int,input().split())
    graph[u-1].append(v-1)
    graph[v-1].append(u-1)

color=list(map(int,input().split()))

#直径を探す-頂点1から最も遠い点lastを出す
queue=deque([])
dist=[-1]*N
dist[0]=0

for g in graph[0]:
    queue.append(g)
    dist[g]=1

while queue:
    node=queue.popleft()

    for next_node in graph[node]:
        if dist[next_node]==-1:
            queue.append(next_node)
            dist[next_node]=dist[node]+1
            last=next_node

#直径を探す-頂点lastから最も遠い点との距離=直径を出す
dist=[-1]*N
dist[last]=0
parent=[-1]*N

for g in graph[last]:
    queue.append(g)
    dist[g]=1
    parent[g]=last

while queue:
    node=queue.popleft()

    for next_node in graph[node]:
        if dist[next_node]==-1:
            queue.append(next_node)
            dist_next_node=dist[node]+1
            dist[next_node]=dist_next_node
            parent[next_node]=node
            last=next_node

D=dist_next_node#この時点でのdist_next_nodeが直径

path=[last]
p=parent[last]
while p!=-1:
    path.append(p)
    p=parent[path[-1]]

if D%2==0:
    center=(path[D//2])
else:
    center=(path[D//2],path[D//2+1])
print(center)
