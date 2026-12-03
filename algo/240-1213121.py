N=int(input())
S=[1]

for i in range(2,N+1):
    S_new=S.copy()
    S_new.append(i)
    for s in S:
        S_new.append(s)
    S=S_new

print(*S)
