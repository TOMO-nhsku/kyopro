import sys
N=int(input())
S=list(input())
T=list(input())

for i in range(N):
    if T[i]!='*' and S[i]!=T[i]:
        print('No')
        sys.exit()

print('Yes')
