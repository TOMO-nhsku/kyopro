import sys
input=sys.stdin.readline

N=int(input())

gift=[[] for _ in range(N)]

for i in range(N):
    K_A=list(map(int,input().split()))
    for j in range(K_A[0]):
        gift[K_A[j+1]-1].append(i+1)

for i in range(N):
    print(len(gift[i]),*gift[i])

