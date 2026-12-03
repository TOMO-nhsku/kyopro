import sys
input=sys.stdin.readline

N,M=map(int,input().split())

'''
bird_day=[set() for _ in range(M)]

for _ in range(N):
    A,D,B=map(int,input().split())
    for i in range(M):
        if i<D-1:
            bird_day[i].add(A)
        else:
            bird_day[i].add(B)

for day in bird_day:
    print(len(day))
'''
bird_day=[[[],[]] for _ in range(M)]
bird_color=[0 for _ in range(N)]

for _ in range(N):
    A,D,B=map(int,input().split())
    bird_day[D-1][0].append(A)
    bird_day[D-1][1].append(B)
    bird_color[A-1]+=1

kind=sum(1 for color in bird_color if color!=0)

for day in bird_day:
    for color_minus in day[0]:
        bird_color[color_minus-1]-=1
        if bird_color[color_minus-1]==0:
            kind-=1

    for color_plus in day[1]:
        bird_color[color_plus-1]+=1
        if bird_color[color_plus-1]==1:
            kind+=1

    print(kind)
        

    
