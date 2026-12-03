queue={'A':0,'B':1,'C':2,'D':3,'E':4}

N,X=input().split()
N=int(N)
X=queue[X]

for _ in range(N):
    S=input()
    if S[X]=='o':
        print('Yes')
        break

else:print('No')
