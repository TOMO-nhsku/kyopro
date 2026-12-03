import sys
N=int(input())
A=list(map(int,input().split()))
B=list(map(int,input().split()))

W=[1]*N

for i in range(N):
    if A[i]>B[i]:
        W[i]=10**16
        print('Yes')
        print(*W)
        sys.exit()

print('No')
