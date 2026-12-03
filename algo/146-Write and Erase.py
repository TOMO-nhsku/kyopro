from collections import defaultdict

N=int(input())
A=defaultdict(int)


for _ in range(N):
    key=input()
    A[key]+=1

print(sum(1 for a in A.values() if a%2==1))
