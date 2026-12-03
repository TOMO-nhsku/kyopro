import heapq
N,M=map(int,input().split())
A=list(map(int,input().split()))

A_heapq=[]

for a in A:
    heapq.heappush(A_heapq,-1*a)

for _ in range(M):
    goods=-1*heapq.heappop(A_heapq)
    heapq.heappush(A_heapq,-1*goods/2)

price=0

for a_heapq in A_heapq:
    price+=(-1*a_heapq)//1

print(int(price))
