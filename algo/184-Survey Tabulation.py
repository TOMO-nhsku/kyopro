from collections import Counter

N=int(input())

S=[]

for _ in range(N):
    s=input()
    s=s.lower()
    S.append(s)

c=Counter(S)

print(max(c.values()))
