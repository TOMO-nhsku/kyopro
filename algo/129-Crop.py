H,W=map(int,input().split())

picture=[]

for _ in range(H):
    C=list(input())
    picture.append(C)

state=0

#処理1
for i in range(H):
    if '#' in picture[i]:
        delete=i
        break
del picture[:delete]

#処理2
for i in range(len(picture)-1,-1,-1):
    if '#' in picture[i]:
        delete=i
        break
del picture[delete+1:]

#処理3
delete=W
for j in range(W):
    for i in range(len(picture)):
        if '#'==picture[i][j]:
            delete=min(delete,j)

for i in range(len(picture)):
    del picture[i][:delete]

#処理4
delete=0
for j in range(len(picture[0])-1,-1,-1):
    for i in range(len(picture)):
        if '#'==picture[i][j]:
            delete=max(delete,j)

for i in range(len(picture)):
    del picture[i][delete+1:]

for pic in picture:
    print(*pic,sep='')
