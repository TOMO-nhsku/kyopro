N=int(input())
A=list(map(int,input().split()))

boss=[0 for _ in range(N)]

for i in range(N-1):
    boss[A[i]-1]+=1

print(*boss,sep='\n')
