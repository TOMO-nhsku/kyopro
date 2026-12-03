import sys
S=list(input())

for i in range(len(S)//2-1,0,-1):
    if S[:i] == S[i:2*i]:
        print(2*i)
        sys.exit()        
