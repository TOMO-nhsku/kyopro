N,M=map(int,input().split())

INF=10**9

root=[[INF]*N for _ in range(N)]
for i in range(N):
    root[i][i]=0

for _ in range(M):
    A,B,C=map(int,input().split())
    root[A-1][B-1]=C

f=0

for k in range(N):
    for i in range(N):
        for j in range(N):
            root[i][j]=min(root[i][j],root[i][k]+root[k][j])
            if root[i][j]!=INF:
                f+=root[i][j]

print(f)
