S=[]
for _ in range(5):
    S.append(list(input()))

count=0

for i in range(5):
    o=0
    for s in S[i]:
        if s=='o':
            o+=1
    count=max(count,o)

for i in range(5):
    o=0
    for j in range(5):
        if S[j][i]=='o':
            o+=1
    count=max(count,o)

o=0
for i in range(5):
    if S[i][i]=='o':
        o+=1
    count=max(count,o)

o=0
for i in range(5):
    if S[i][4-i]=='o':
        o+=1
    count=max(count,o)

print(5-count)
