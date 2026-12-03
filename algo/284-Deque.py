N=int(input())
a=list(map(int,input().split()))

#dp[i][j]→[i,j)区間でゲームした時のX-Y

dp=[[0]*(N+1) for _ in range(N+1)]

for i in range(1,N+1):
    dp[i][i]=0

for i in range(N):
    for j in range(N-i):
        if (N-i)%2==1:#Xの手番
            dp[j][i+1+j]=max(dp[j][i+j]+a[i+j],dp[j+1][i+1+j]+a[j])
        else:
            dp[j][i+1+j]=min(dp[j][i+j]-a[i+j],dp[j+1][i+1+j]-a[j])

print(dp[0][N])
