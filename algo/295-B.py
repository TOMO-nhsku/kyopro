import sys
K=int(input())
A=list(map(int,input().split()))

if 9 in A:
    print(min(A))
    sys.exit()

print(-1)
