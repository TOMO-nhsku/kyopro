import sys
sys.setrecursionlimit(10**6)
N,A,B,C=map(int,input().split())
l=[]
for _ in range(N):
    l.append(int(input()))
num=[0,1,2,3]
MP=float('inf')


def dfs(L):
    global MP
    if len(L)==N:
        a,b,c,merge=0,0,0,-30
        for i in range(N):
            if L[i]==1:
                a+=l[i]
                merge+=10
            if L[i]==2:
                b+=l[i]
                merge+=10
            if L[i]==3:
                c+=l[i]
                merge+=10

        if a==0 or b==0 or c==0:
            return
                
        MP=min(MP,abs(A-a)+abs(B-b)+abs(C-c)+merge)
        return
    for n in num:
        L.append(n)
        dfs(L)
        L.pop()

dfs([])
print(MP)
