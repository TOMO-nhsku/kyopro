N,K=map(int,input().split())
A=list(map(int,input().split()))

def can_cut(length):
    cut=0
    for a in A:
        cut+=(a+length-1)//length-1
        if cut>K:
            return False
    return True
    
ok=10**9
ng=0

while ok-ng>1:
    mid=(ok+ng)//2
    if can_cut(mid):
        ok=mid
    else:
        ng=mid

print(ok)
