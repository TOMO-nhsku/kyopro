import sys
N,X=map(int,input().split())

c=[0]*N
dis=0

for i in range(N):
    a,b=map(int,input().split())
    dis+=min(a,b)
    c[i]=abs(a-b)

restdis=X-dis

if dis>X:
    print('No')
    sys.exit()
if dis==X or restdis==c[N-1]:
    print('Yes')
    sys.exit()

dp=[[False]*restdis for _ in range(N)]
#n回のジャンプでx進むことができる→dp[n-1][x-1]=True

for i in range(N-1):
    if c[i]<=restdis:
        dp[i][c[i]-1]=True
    for j in range(restdis):
        if dp[i][j]:
            dp[i+1][j]=True
            if j+1+c[i+1]<=restdis:
                dp[i+1][j+c[i+1]]=True

print('Yes' if dp[N-1][restdis-1] else 'No')
