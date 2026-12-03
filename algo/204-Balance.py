N=int(input())
W=list(map(int,input().split()))

S_1=0
S_2=sum(W)
diff=S_2

for i in range(N):
    S_1+=W[i]
    S_2-=W[i]
    diff=min(diff,abs(S_1-S_2))

print(diff)
    
