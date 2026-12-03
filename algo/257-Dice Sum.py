from collections import deque
N,M,K=map(int,input().split())

dp=[[0]*K for _ in range(N)]#dp[n][k]:n個目までで和がkになる場合の数

for i in range(min(M,K)):
    dp[0][i]=1

for i in range(N-1):
    queue=deque([])
    SUM=0
    for j in range(i,K-1):
        SUM+=dp[i][j]
        queue.append(dp[i][j])
        if len(queue)>M:
            SUM-=queue.popleft()
        SUM=SUM%998244353
        dp[i+1][j+1]+=SUM

print(sum(dp[N-1])%998244353)
