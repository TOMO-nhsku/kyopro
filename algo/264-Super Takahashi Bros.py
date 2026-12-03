import heapq
import sys
input = sys.stdin.readline
N=int(input())

time=[float('inf')]*N
time[0]=0
node_edge=[]

for i in range(N-1):
    A,B,X=map(int,input().split())
    node_edge.append([(A,i+1),(B,X-1)])#時間、場所のタプル

queue=[(0,0)]

while queue:
    current_time,current_node=heapq.heappop(queue)
    if current_node==N-1:
        continue
    if time[node_edge[current_node][0][1]]>current_time+node_edge[current_node][0][0]:
        time[node_edge[current_node][0][1]]=current_time+node_edge[current_node][0][0]
        heapq.heappush(queue,(current_time+node_edge[current_node][0][0],node_edge[current_node][0][1]))
    if time[node_edge[current_node][1][1]]>current_time+node_edge[current_node][1][0]:
        time[node_edge[current_node][1][1]]=current_time+node_edge[current_node][1][0]
        heapq.heappush(queue,(current_time+node_edge[current_node][1][0],node_edge[current_node][1][1]))

print(time[N-1])
