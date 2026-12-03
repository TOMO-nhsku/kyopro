from collections import deque
N,M=map(int,input().split())

graph=[[] for _ in range(N)]
S=[]
S_in=[0]*N
dp=[-1]*N

for _ in range(M):
    x,y=map(int,input().split())
    graph[x-1].append(y-1)
    S_in[y-1]+=1

for i in range(N):
    if S_in[i]==0:
        S.append(i)
        dp[i]=0

L=[]
S=deque(S)

while S:
    node=S.popleft()
    L.append(node)
    for _ in range(len(graph[node])):
        m=graph[node].pop()
        S_in[m]-=1
        if S_in[m]==0:
            S.append(m)
        dp[m]=max(dp[m],dp[node]+1)

print(max(dp))
