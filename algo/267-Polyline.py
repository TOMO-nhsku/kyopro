N,K=map(int,input().split())
A=list(map(int,input().split()))

count=0

for i in range(N-1):
    if (A[i]-K)*(A[i+1]-K)<0:
        count+=1

for i in range(N):
    if A[i]==K:
        count+=1

print(count)
