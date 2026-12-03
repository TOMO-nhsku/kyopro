N=int(input())
A=list(map(int,input().split()))

move=[(0,0)]
now=0
pos=[0]

for i in range(N):
    now+=A[i]
    pos.append(now)
    move.append((min(move[i][0],now),max(move[i][1],now)))

minus=move[N][0]
plus=move[N][1]
been=plus-minus+1

move_reverse=[(now,now)]
for i in range(N):
    now-=A[N-1-i]
    move_reverse.append((min(move_reverse[i][0],now),max(move_reverse[i][1],now)))

move_reverse.reverse()

for i in range(N):
    minus_i=min(move[i][0],move_reverse[i+1][0]-2*A[i])
    plus_i=max(move[i][1],move_reverse[i+1][1]-2*A[i])
    been=max(been,plus_i-minus_i+1)

print(been)
