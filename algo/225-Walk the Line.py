import bisect
N,S,L=map(int,input().split())
A=list(map(int,input().split()))

l_1=A[:S-1]
l_1.reverse()
r_1=A[S-1:]

l_2=[]
r_2=[]
l_ts=0
r_ts=0

for l_i in l_1:
    l_ts+=2*l_i
    l_2.append(l_ts)

for r_i in r_1:
    r_ts+=2*r_i
    r_2.append(r_ts)

visit=1

walked=0
for i in range(len(l_1)):
    walked+=l_1[i]
    if walked>L:
        break
    visit=max(visit,i+bisect.bisect_right(r_2,L-walked)+2)

walked=0
for i in range(len(r_1)):
    walked+=r_1[i]
    if walked>L:
        break
    visit=max(visit,i+bisect.bisect_right(l_2,L-walked)+2)

print(visit)
