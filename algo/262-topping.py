N,V=map(int,input().split())
W=list(map(int,input().split()))

glad=0

for i in range(N-2):
    for j in range(i+1,N-1):
        for k in range(j+1,N):
            if i+j+k<=V-3:
                glad=max(glad,W[i]+W[j]+W[k])

print(glad)
