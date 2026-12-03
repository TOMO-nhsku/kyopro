N=int(input())

INF=7*(10**12)

dp=[INF]*N
dp[0]=0

for i in range(N-1):
    L,P=map(int,input().split())
    for j in range(i,-1,-1):
        if j+1>=L:
            dp[j+1]=min(dp[j+1],dp[j]+P)

L,P=map(int,input().split())

if L>N:
    print(-1)
elif dp[L-1]==INF:
    print(-1)
else:
    print(dp[L-1]+P)
