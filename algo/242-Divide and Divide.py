from collections import defaultdict
import sys
sys.setrecursionlimit(10**6)

N=int(input())

memo=defaultdict(int)

def divide(n):
    if n==2:
        return 2
    
    if n==3:
        return 5
    
    if memo[n]!=0:
        return memo[n]

    res=n+divide(n//2)+divide((n+1)//2)
    memo[n]=res
    return res

print(divide(N))
