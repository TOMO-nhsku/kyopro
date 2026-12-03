from sortedcontainers import SortedList
N,L,R=map(int,input().split())
A=list(map(int,input().split()))

S=[0]
s=0
for a in A:
    S.append(a+s)
    s+=a

sl=SortedList([])
count=0
for s in S:
    count+=sl.bisect_right(s-L)-sl.bisect_left(s-R)
    sl.add(s)
print(count)
#N+1個のs毎にO(logN)のbisectを行っているので計算量はO(NlogN)
