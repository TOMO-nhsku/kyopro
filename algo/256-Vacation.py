N=int(input())
dp=[[0,0,0] for _ in range(N)]

dp[0][0],dp[0][1],dp[0][2]=map(int,input().split())

for i in range(N-1):
    a,b,c=map(int,input().split())
    dp[i+1][0]=a+max(dp[i][1],dp[i][2])
    dp[i+1][1]=b+max(dp[i][2],dp[i][0])
    dp[i+1][2]=c+max(dp[i][0],dp[i][1])

print(max(dp[N-1][0],dp[N-1][1],dp[N-1][2]))
