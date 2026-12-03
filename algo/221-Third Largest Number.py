import heapq
N=int(input())
A=list(map(int,input().split()))

A_r=[A[0],A[1],A[2]]
heapq.heapify(A_r)
r=A_r[0]
print(r)

for i in range(3,N):
    if A[i]>r:
        heapq.heappop(A_r)
        heapq.heappush(A_r,A[i])
        r=A_r[0]
    print(r)
