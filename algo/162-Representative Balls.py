N,M=map(int,input().split())

color=[-1]*M

for _ in range(N):
    C,S=map(int,input().split())
    color[C-1]=max(color[C-1],S)

print(*color)
