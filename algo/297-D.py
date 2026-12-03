from collections import defaultdict

N=int(input())
A=list(map(int,input().split()))

d = defaultdict(int)

count=1
d[A[0]]+=1

for i in range(1,N):
    if A[i]!=A[i-1]:
        count+=i-d[A[i]]
    d[A[i]]+=1

print(count)
