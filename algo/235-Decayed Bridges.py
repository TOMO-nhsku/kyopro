from collections import deque
class UnionFind:
    def __init__(self, n):
        self.parents = [-1] * n

    def find(self, x):
        if self.parents[x] < 0:
            return x
        else:
            self.parents[x] = self.find(self.parents[x])
            return self.parents[x]

    def union(self, x, y):
        x = self.find(x)
        y = self.find(y)
        
        if x == y:
            return

        if self.parents[x] > self.parents[y]:
            x, y = y, x 
            
        self.parents[x] += self.parents[y] 
        self.parents[y] = x

    def size(self, x):
        return -self.parents[self.find(x)]
    
N,M=map(int,input().split())
bridge=[tuple(map(int,input().split())) for _ in range(M)]

inconv=deque([])
island=UnionFind(N)
pair=(N*(N-1))//2

for i in range(M-1,-1,-1):
    A=bridge[i][0]-1
    B=bridge[i][1]-1
    inconv.appendleft(pair)
    if island.find(A)!=island.find(B):
        pair-=island.size(A)*island.size(B)
        island.union(A,B)
        

for inc in inconv:
    print(inc)
