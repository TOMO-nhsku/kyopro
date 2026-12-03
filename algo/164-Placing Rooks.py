import sys
input = sys.stdin.readline

N,M=map(int,input().split())

tate=[0]*N
yoko=[0]*N

for _ in range(M):
    R,C=map(int,input().split())
    if tate[R-1]!=0 and yoko[C-1]==0:
        yoko[tate[R-1]-1]=0

    if tate[R-1]==0 and yoko[C-1]!=0:
        tate[yoko[C-1]-1]=0

    if tate[R-1]!=0 and yoko[C-1]!=0:
        tate[yoko[C-1]-1],yoko[tate[R-1]-1]=0,0

    tate[R-1],yoko[C-1]=C,R

print(sum(1 for i in range(N) if tate[i]!=0))
