N,D=map(int,input().split())
X=list(map(int,input().split()))

ans=[]

for i in range(N):
    state=0
    for j in range(N):
        if i!=j and abs(X[i]-X[j])<D:
            state=1
    if state==0:
        ans.append(i+1)

print(len(ans))
print(*ans)
