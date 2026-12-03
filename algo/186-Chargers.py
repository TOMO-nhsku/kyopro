import heapq
import sys
input = sys.stdin.readline

Q,V=map(int,input().split())

battery=[]

for _ in range(Q):
    query=list(input().split())

    if query[0]=='1':
        heapq.heappush(battery,int(query[1])-int(query[2]))

    if query[0]=='2':
        if len(battery)!=0:
            volume=heapq.heappop(battery)*(-1)
            print(min(V,volume+int(query[1])))
        else:
            print(-1)
    
