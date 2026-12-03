from collections import defaultdict
N=int(input())

memo=defaultdict(int)

def f_x(k):
    if k==0:
        return 1
    if memo[k]!=0:
        return memo[k]

    res=f_x(k//2)+f_x(k//3)
    memo[k]=res
    return res

print(f_x(N))
    
