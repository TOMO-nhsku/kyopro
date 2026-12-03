from collections import Counter
N=int(input())
A=list(map(int,input().split()))

c=Counter(A)
SUM=sum(A)

for a in c.keys():
    SUM-=a*(2*(c[a]//2))

print(SUM)

