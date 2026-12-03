N=int(input())
A=list(map(int,input().split()))
B=list(map(int,input().split()))
C=list(map(int,input().split()))

pre=-1
sat=0

for a in A:
    sat+=B[a-1]
    if a==pre+1:
        sat+=C[a-2]
    pre=a
    
print(sat)
