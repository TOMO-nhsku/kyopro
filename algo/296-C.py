import sys
N=int(input())
A=list(map(int,input().split()))
B=list(map(int,input().split()))

l=N
for i in range(N):
    if A[i]!=B[i]:
        l=i
        break

r=0
for i in range(N-1,-1,-1):
    if A[i]!=B[i]:
        r=i
        break
       
#A[l]からA[r]まで異なる

if l>r:
    print('Yes')
    sys.exit()

a_1=A[l:r+1]
a_1.append(a_1.pop(0))
a_2=A[l:r+1]
a_2.insert(0,a_2.pop(-1))
b=B[l:r+1]
print('Yes' if (a_1==b)or(a_2==b) else 'No')

