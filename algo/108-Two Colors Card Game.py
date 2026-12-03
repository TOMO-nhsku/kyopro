from collections import defaultdict
d = defaultdict(int)

N=int(input())
for _ in range(N):
  key=input()
  d[key] += 1

M=int(input())
for _ in range(M):
  key=input()
  d[key] -= 1

d_max=max(d.values())
print(max(d_max,0))



