import sys
N,W=map(int,input().split())

dif=[0]*(2*(10**5)+1)
T_max=2*(10**5)+1

for _ in range(N):
    S,T,P=map(int,input().split())
    dif[S]+=P
    dif[T]-=P
    T_max=max(T,T_max)

usage=0

for i in range(T_max):
    usage+=dif[i]
    if usage>W:
        print('No')
        sys.exit()

print('Yes')
        
    
