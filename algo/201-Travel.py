import itertools
N,K=map(int,input().split())
T=[]
for _ in range(N):
    t=list(map(int,input().split()))
    T.append(t)

l=[i for i in range(1,N)]
count=0

for v in itertools.permutations(l,N-1):
    dist=T[0][v[0]]+T[v[N-2]][0]
    for i in range(N-2):
        dist+=T[v[i]][v[i+1]]
    if dist==K:
        count+=1

print(count)
