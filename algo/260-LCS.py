s=input()
t=input()

S=len(s)
T=len(t)

dp=[[0 for _ in range(T+1)] for _ in range(S+1)]
#dp[x][y]:sのx文字目までとった時に、tのy文字目までとる時の最長の文字列

for i in range(1,S+1):
    for j in range(1,T+1):
        if s[i-1]==t[j-1]:
            dp[i][j]=dp[i-1][j-1]+1
            
        dp[i][j]=max(dp[i][j],dp[i-1][j],dp[i][j-1])

i,j=S,T
ans=[]
while i>0 and j>0:
    if s[i-1]==t[j-1]:
        ans.append(s[i-1])
        i,j=i-1,j-1
    elif dp[i][j]==dp[i-1][j]:
        i=i-1
    else:
        j=j-1

ans.reverse()
print(*ans,sep='')

