N,M,K=map(int,input().split())
A=list(map(int,input().split()))

eat=[0]*N
cal=0

for i in range(M):
    if cal+A[i]<=K:
        cal+=A[i]
        eat[i]=1
        print('Yes')
    else:
        print('No')

for i in range(N-M):
    cal-=A[i]*eat[i]
    if cal+A[i+M]<=K:
        cal+=A[i+M]
        eat[i+M]=1
        print('Yes')
    else:
        print('No')
