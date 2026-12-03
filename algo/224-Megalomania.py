from collections import defaultdict
import sys
input = sys.stdin.readline

N=int(input())

job=defaultdict(int)
for _ in range(N):
    A,B=map(int,input().split())
    job[B]+=A

deadline=list(job.keys())
deadline.sort()

worktime=0

for deadtime in deadline:
    worktime+=job[deadtime]
    if worktime>deadtime:
        print('No')
        sys.exit()

print('Yes')
