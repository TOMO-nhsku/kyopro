import sys
N,M=map(int,input().split())

num=[0]*N
if N==1:
    num[0]=0
else:
    num[0]=1
num_check=[0]*N

for _ in range(M):
    s,c=map(int,input().split())
    if (num_check[s-1]==1 and num[s-1]!=c):
        print(-1)
        sys.exit()
    num[s-1]=c
    num_check[s-1]=1

if num[0]==0 and N!=1:
    print(-1)
    sys.exit()

print(*num,sep='')
