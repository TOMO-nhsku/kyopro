import sys
N,W=map(int,input().split())

dp=[float('inf')]*(10**5+1)
dp[0]=0

for _ in range(N):
    w,v=map(int,input().split())
    for j in range(10**5,v-1,-1):
        dp[j]=min(dp[j],dp[j-v]+w)

for i in range(10**5,-1,-1):
    if dp[i]<=W:
        print(i)
        sys.exit()
        
