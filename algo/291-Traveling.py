import sys
N=int(input())
time=0
place=(0,0)
for _ in range(N):
    t,x,y=map(int,input().split())
    dist=abs(x-place[0])+abs(y-place[1])

    if (t-time < dist) or ((t-time)%2 != dist%2):
        print('No')
        sys.exit()

    time,place=t,(x,y)
    
print('Yes')
        
