from collections import Counter

N=int(input())
C=list(map(int,input().split()))

color=Counter(C)
print(N-max(color.values()))
