A,B,X=map(int,input().split())

def buy(num):
    return A*num+B*(len(str(num)))<=X

l=0
r=10**9+1

while r-l>1:
    mid=(l+r)//2
    if buy(mid):
        l=mid
    else:
        r=mid

print(l)
