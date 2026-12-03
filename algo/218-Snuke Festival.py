import bisect
import sys
input = sys.stdin.readline
N=int(input())
A=list(map(int,input().split()))
B=list(map(int,input().split()))
C=list(map(int,input().split()))

A.sort()
B.sort()
C.sort()
count=0
B_C=[]
b_c=0

for b_i in range(N-1,-1,-1):
    b_c+=N-bisect.bisect(C,B[b_i])
    B_C.append(b_c)

B_C.reverse()

for a in A:
    place=bisect.bisect(B,a)
    if place!=N:
        count+=B_C[bisect.bisect(B,a)]
        
print(count)
