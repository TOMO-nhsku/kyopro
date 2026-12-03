N,Q=map(int,input().split())
S=input()

AC=[0]*len(S)
count=0

for i in range(len(S)-1):
    if S[i]=='A' and S[i+1]=='C':
        count+=1
    AC[i+1]=count

for _ in range(Q):
    l,r=map(int,input().split())
    print(AC[r-1]-AC[l-1])
