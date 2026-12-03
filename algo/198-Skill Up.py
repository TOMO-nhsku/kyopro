N,M,X=map(int,input().split())

book=[]
for _ in range(N):
    book.append(list(map(int,input().split())))

cost=10**7
for i in range(2 ** N):
    buy=[0]*(M+1)
    for j in range(N):
        if ((i >> j)&1):
            for m in range(M+1):
                buy[m]+=book[j][m]
    
    if all(b>=X for b in buy[1:]):
        cost=min(cost,buy[0])

print(-1 if cost==10**7 else cost)
            

