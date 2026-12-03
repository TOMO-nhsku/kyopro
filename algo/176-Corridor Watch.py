M,D=map(int,input().split())
S=list(input())

obs=[0]*M

for i in range(M):
    if S[i]=='G':
        for j in range(max(0,i-D),min(M,i+D+1)):
            obs[j]+=1

print(obs.count(0))
