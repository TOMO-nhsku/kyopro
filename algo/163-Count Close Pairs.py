N=int(input())

count=0
R=2

for L in range(1,N):
    for r in range(max(R,L+1),N+1):
        print('?',L,r)
        ans=input()
        if ans=='No':
            R=r
            count+=R-L-1
            break
        if r==N:
            R=N
            count+=R-L
            break
    
print('!',count)
