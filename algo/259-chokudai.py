S=input()
N=len(S)

dp=[0]*8
mod=10**9 + 7

for i in range(N):
    if S[i]=='i':
        dp[7]=(dp[7]+dp[6])%mod
    if S[i]=='a':
        dp[6]=(dp[6]+dp[5])%mod
    if S[i]=='d':
        dp[5]=(dp[5]+dp[4])%mod
    if S[i]=='u':
        dp[4]=(dp[4]+dp[3])%mod
    if S[i]=='k':
        dp[3]=(dp[3]+dp[2])%mod
    if S[i]=='o':
        dp[2]=(dp[2]+dp[1])%mod
    if S[i]=='h':
        dp[1]=(dp[1]+dp[0])%mod
    if S[i]=='c':
        dp[0]=(dp[0]+1)%mod

print(dp[7])
