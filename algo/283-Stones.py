N,K=map(int,input().split())
a=list(map(int,input().split()))
a.sort()

dp=[False]*(K+1)

for i in range(1,K+1):
    for j in range(N):
        if i-a[j]<0:
            break
        elif dp[i-a[j]]==False:
            dp[i]=True
            break

print('First' if dp[K] else 'Second')
