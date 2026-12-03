from collections import deque

N=int(input())
A=list(map(int,input().split()))

A.sort()

A_minus=deque()
A_plus=deque()

for a in A:
    if a < 0:
        A_minus.append(a)
    if a > 0:
        A_plus.append(a)

place=0
dist=0

for _ in range(N):
    if len(A_minus)!=0:
        m=place-A_minus[-1]
    else:
        m=float('inf')
        
    if len(A_plus)!=0:
        p=A_plus[0]-place
    else:
        p=float('inf')
        
    if m<=p:
        dist+=m
        place=A_minus.pop()
    else:
        dist+=p
        place=A_plus.popleft()

print(dist)
        
        
