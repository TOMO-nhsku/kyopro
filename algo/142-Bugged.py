N=int(input())

score=[]

for _ in range(N):
    s=int(input())
    score.append(s)

score.sort()

max_score=sum(score)

if max_score%10==0:
    for s in score:
        if s%10!=0:
            print(max_score-s)
            break
    else:print(0)

else:print(max_score)


