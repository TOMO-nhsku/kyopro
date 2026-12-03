N=int(input())

s=[]

for _ in range(N):
    s.append(sorted(input()))

s.sort()

count=0
l=0

for r in range(1,N):
    if s[r]!=s[r-1]:
        count+=((r-l)*(r-l-1))//2
        l=r

if s[N-2]==s[N-1]:
    count+=((N-l)*(N-l-1))//2

print(count)
