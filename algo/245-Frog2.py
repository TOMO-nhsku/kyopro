N,K=map(int,input().split())
h=list(map(int,input().split()))

dp=[float('inf')]*N
dp[0]=0

for i in range(N-1):
    for j in range(i+1,min(N,i+K+1)):
        dp[j]=min(dp[j],dp[i]+abs(h[j]-h[i]))

print(dp[N-1])
