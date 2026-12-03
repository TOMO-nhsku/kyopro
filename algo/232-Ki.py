from collections import deque
N,Q=map(int,input().split())

Ki=[[] for _ in range(N)]
for _ in range(N-1):
    a,b=map(int,input().split())
    Ki[a-1].append(b-1)
    Ki[b-1].append(a-1)

counter=[0]*N
dist=[0]*N
dist[0]=1

for _ in range(Q):
    p,x=map(int,input().split())
    counter[p-1]+=x

queue=deque([])
for to in Ki[0]:
    queue.append([0,to])
    dist[to]=1

while queue:
    start,goal=queue.popleft()
    counter[goal]+=counter[start]
    for next_goal in Ki[goal]:
        if dist[next_goal]==0:
            queue.append([goal,next_goal])
            dist[next_goal]=1

print(*counter)
    
