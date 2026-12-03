import sys
sys.setrecursionlimit(10**6)
N,M,Q=map(int,input().split())
requirement=[list(map(int,input().split())) for _ in range(Q)]
ans=0

def point(R):
    get=0
    for req in requirement:
        if R[req[1]-1]-R[req[0]-1] == req[2]:
            get+=req[3]
    return get

def dfs(A):
    global ans
    if len(A)==N:
        ans=max(ans,point(A))
        return
    for i in range(A[-1],M+1):
        A.append(i)
        dfs(A)
        A.pop()

for i in range(1,M+1):
    dfs([i])
print(ans)
