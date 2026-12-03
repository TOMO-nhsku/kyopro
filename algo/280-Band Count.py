import bisect
import sys
input = sys.stdin.readline

H,W,N,Q=map(int,input().split())

gyo=[]
retu=[]

for _ in range(N):
    R,C=map(int,input().split())
    gyo.append(R)
    retu.append(C)

gyo.sort()
retu.sort()

for _ in range(Q):
    q,l,r=map(int,input().split())
    if q==1:
        print(bisect.bisect_right(gyo,r)-bisect.bisect_left(gyo,l))
    if q==2:
        print(bisect.bisect_right(retu,r)-bisect.bisect_left(retu,l))
