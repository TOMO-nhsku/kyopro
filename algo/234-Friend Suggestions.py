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

N,M,K=map(int,input().split())

frienemy=[set() for _ in range(N)]

friend=UnionFind(N)
for _ in range(M):
    A,B=map(int,input().split())
    friend.union(A-1,B-1)
    frienemy[A-1].add(B-1)
    frienemy[B-1].add(A-1)

for _ in range(K):
    C,D=map(int,input().split())
    if friend.find(C-1)==friend.find(D-1):
        frienemy[C-1].add(D-1)
        frienemy[D-1].add(C-1)

for i in range(N):
    frienemy[i]=friend.size(i)-len(frienemy[i])-1

print(*frienemy)

    
