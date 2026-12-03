from collections import deque
import sys
input = sys.stdin.readline
N=int(input())
connect=[[] for _ in range(N)]
for i in range(N-1):
    A,B=map(int,input().split())
    connect[A-1].append([B-1,i])
    connect[B-1].append([A-1,i])

seq=[0]
seq_set=set([0])
child=[[] for _ in range(N)]
parent=[[] for _ in range(N)]

for s in seq:
    for c in connect[s]:
        if not c[0] in seq_set:
            seq.append(c[0])
            seq_set.add(c[0])
            child[s].append(c[0])
            parent[c[0]]=[s,c[1]]

size=[1]*N
n=N//2
base=0
score=[0]*N

for i in range(N-1, 0, -1):
    size[parent[seq[i]][0]] += size[seq[i]]
    x = parent[seq[i]][1] + 1
    
    if size[seq[i]] <= n:
        base += x
        score[seq[i]] -= x
    else:
        score[seq[i]] += x

for s in seq:
    for c in child[s]:
        score[c] += score[s]

for i in range(N):
    score[i] += base
    
print(*score)

