import sys
input = sys.stdin.readline

Q=int(input())

d={}
latest=1

for i in range(Q):
    query=input()
    if not query in d:
        d[query]=latest
        latest+=1
    print(d[query])
