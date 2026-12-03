from collections import deque

N,M=map(int,input().split())
road=[[] for _ in range(N)]

for _ in range(M):
    A,B=map(int,input().split())
    road[A-1].append(B-1)
    road[B-1].append(A-1)

visit=[-1]*N
visit[0]=0

queue=deque([])
for road_1 in road[0]:
    queue.append([0,road_1])

while queue:
    start,to=queue.popleft()
    if visit[to]==-1:
        visit[to]=start+1
        for road_i in road[to]:
            if visit[road_i]==-1:
                queue.append([to,road_i])

print('Yes')
for i in range(N-1):
    print(visit[i+1])
