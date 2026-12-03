import sys
input=sys.stdin.readline

N=int(input())

point={}

for _ in range(N):
    X,Y=map(int,input().split())
    point[X]=Y

count=0
height=N+1

for i in range(N):
    if point[i+1]<height:
        count+=1
        height=point[i+1]

print(count)
    
