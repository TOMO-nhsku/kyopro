N,Q=map(int,input().split())
K=list(map(int,input().split()))

before=[i+1 for i in range(N)]
after=before.copy()

for i in range(Q):
    for k in range(K[i]):
        after[k]=(-1)*(before[K[i]-1-k])
    before=after.copy()

for a in after:
    print(a)
