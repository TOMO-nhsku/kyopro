import sys
from collections import defaultdict

sys.setrecursionlimit(10**6)
N,M=map(int,input().split())

memo=defaultdict(lambda:-1)

for _ in range(M):
    a=int(input())
    memo[a]=0

if memo[N-1]==-1:
    memo[N-1]=1
if memo[N-2]==-1:
    memo[N-2]=memo[N-1]+1

def step(n):
    if n==N-1:
        return memo[N-1]
    if n==N-2:
        return memo[N-2]
    if memo[n]!=-1:
        return memo[n]

    ret=(step(n+1)+step(n+2))%1000000007
    if memo[n]==-1:
        memo[n]=ret
    return ret

print(step(0))
        
