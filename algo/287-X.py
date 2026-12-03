from collections import Counter
import sys
input = sys.stdin.readline

N,M=map(int,input().split())

first=[0]*N
second=[[] for _ in range(N)]

for _ in range(M):
    A,B=map(int,input().split())
    A,B=A-1,B-1
    first[A]+=1
    second[A].append(B)

for i in range(N):
    second[i]=Counter(second[i])

topscore=max(first)
top=first.index(topscore)
select=[top]*N
selectscore=[topscore]*N

for i in range(N):
    if i==top:
        continue
    
    for vs in second[i].keys():
        get=first[vs]+second[i][vs]
        if get>selectscore[i] or (get==selectscore[i] and vs<select[i]):
            select[i]=vs
            selectscore[i]=get

for i in second[top].keys():
    first[i]+=second[top][i]

first[top]=0
select[top]=first.index(max(first))

for s in select:
    print(s+1)
