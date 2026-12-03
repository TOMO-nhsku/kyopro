import bisect
N,M,K=map(int,input().split())
A=list(map(int,input().split()))
B=list(map(int,input().split()))

B_sum=[]
B_current=0

for b in B:
    B_current+=b
    B_sum.append(B_current)

book=bisect.bisect(B_sum, K)
A_current=0

for i in range(N):
    A_current+=A[i]
    if A_current>K:
        break
    book=max(book,i+1+bisect.bisect(B_sum,K-A_current))

print(book)
