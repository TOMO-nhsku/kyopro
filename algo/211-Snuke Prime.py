from collections import defaultdict
import sys
input = sys.stdin.readline

N,C=map(int,input().split())

day=set()
diff=defaultdict(int)

for _ in range(N):
    a,b,c=map(int,input().split())
    day.add(a)
    day.add(b+1)
    diff[a]+=c
    diff[b+1]-=c

day=list(day)
day.sort()
    
pay=0
pay_sum=0

for i in range(len(diff)-1):
    pay+=diff[day[i]]
    pay_sum+=min(pay,C)*(day[i+1]-day[i])

print(pay_sum)
