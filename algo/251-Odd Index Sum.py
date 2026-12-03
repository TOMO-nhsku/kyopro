N=int(input())
A=list(map(int,input().split()))

AS=0
for i in range(0,N,2):
    AS+=A[i]

print(AS)
