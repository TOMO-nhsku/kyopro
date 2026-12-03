import sys
input=sys.stdin.readline

N=int(input())
a=[]

for _ in range(N):
    a_i=int(input())
    a.append(a_i)

a_current=1
count=0

for _ in range(N):
    a_current=a[a_current-1]
    count+=1
    if a_current==2:
        print(count)
        sys.exit()

print(-1)
