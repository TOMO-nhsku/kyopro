N=int(input())
INF=10**9

city=[]

for _ in range(N):
    X,Y,Z=map(int,input().split())
    city.append((X,Y,Z))

cost=[[] for _ in range(N)]

for i in range(N):
    for j in range(N):
        cost[i].append(abs(city[j][0]-city[i][0])+abs(city[j][1]-city[i][1])+max(0,city[j][2]-city[i][2]))

dp=[[INF]*2**N for _ in range(N)]
dp[0][1]=0
#dp[i][S]:都市1から出発し、S/{i}の都市を経て都市i(0-indexed)にいる時の最小コスト(Sはiを含む)
#S:訪問済みの都市j(0-indexed)に対してsum 2**j

for s in range(1,2**N-1):
    for i in range(N):#dp[i][s]からdp[j][s | 1<<j]に配る
        if dp[i][s]==INF:
            continue
        for j in range(N):
            dp[j][s|1<<j]=min(dp[j][s|1<<j],dp[i][s]+cost[i][j])

ans=INF
for i in range(N):
    ans=min(ans,dp[i][2**N-1]+cost[i][0])
print(ans)