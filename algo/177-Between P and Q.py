import itertools

N=int(input())
P=tuple(map(int,input().split()))
Q=tuple(map(int,input().split()))

num=[i for i in range(1,N+1)]

print(sum(1 for v in itertools.permutations(num) if P<v<Q))
