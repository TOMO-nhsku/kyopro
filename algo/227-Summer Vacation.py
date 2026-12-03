import heapq
N,M=map(int,input().split())

DAYJOB=[[] for _ in range(M)]

for _ in range(N):
    A,B=map(int,input().split())
    if A<=M:
        DAYJOB[A-1].append(B)

JOB=[]
heapq.heapify(JOB)
reward=0

for day in DAYJOB:
    for job in day:
        heapq.heappush(JOB,-1*job)
    if JOB:
        reward-=heapq.heappop(JOB)
    
print(reward)
