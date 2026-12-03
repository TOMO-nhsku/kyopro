N,W=map(int,input().split())

dp=[[0]*(W+1) for _ in range(N+1)]#dp[n][w]:nまで入れた時重さwの価値 #1-index

w,v=map(int,input().split())
dp[1][w]=v

for i in range(1,N):
    w,v=map(int,input().split())
    dp[i+1][w]=max(dp[i+1][w],v)
    for j in range(1,W+1):
        if dp[i][j]!=0:
            dp[i+1][j]=max(dp[i+1][j],dp[i][j])
            if j+w<=W:
                dp[i+1][j+w]=max(dp[i+1][j+w],dp[i][j]+v)

print(max(dp[N]))
            
