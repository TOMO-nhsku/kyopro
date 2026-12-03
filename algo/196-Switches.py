N,M=map(int,input().split())

light=[]
for _ in range(M):
    light.append(list(map(int,input().split())))

p=list(map(int,input().split()))


count=0

for i in range(2 ** N):
    switch=set()
    for n in range(N):
        if ((i>>n) & 1):
            switch.add(n+1)

    state=0
    for m in range(M):
        if len(switch & set(light[m][1:]))%2==p[m]:
            state+=1

    if state==M:
        count+=1

print(count)
