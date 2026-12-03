N,K=map(int,input().split())
S=list(input())

group=[[] for _ in range(K)]

for i in range(N):
    group[i%K].append(S[i])

count=0

for g in group:
    recent=0
    for i in range(len(g)):
        if g[i]=='.':
            recent=0
        else:
            if recent==0:
                count+=1
            recent=1
            
print(count)
