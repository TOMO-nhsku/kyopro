N,W=map(int,input().split())
A=[]
B=[]

for _ in range(N):
    a,b=map(int,input().split())
    A.append(a)
    B.append(b)

log=0

for i in range(2 ** N):
    taste=0
    size=0
    for j in range(N):  
        if ((i >> j) & 1):  
            taste+=A[j]
            size+=B[j]
    if size<=W:
        log=max(log,taste)
print(log)
