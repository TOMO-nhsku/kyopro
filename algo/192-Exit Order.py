import sys
N=int(input())
P=list(map(int,input().split()))

for i in range(N//10):
    if max(P[10*i:10*(i+1)])>10*(i+1):
        print('No')
        sys.exit()

print('Yes')
