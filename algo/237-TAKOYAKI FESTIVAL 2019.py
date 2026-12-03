N=int(input())
d=list(map(int,input().split()))

hp=0
for i in range(N-1):
    for j in range(i+1,N):
        hp+=d[i]*d[j]

print(hp)
