from collections import deque
import sys

H,W=map(int,input().split())

grid=[]
white=0
for _ in range(H):
    line=list(input())
    grid.append(line)
    white+=line.count('.')
    
dist=[[-1]*W for _ in range(H)]
dist[0][0]=0

queue=deque([[0,0]])

directions=[(1,0),(-1,0),(0,1),(0,-1)]

while queue:
    h,w=queue.popleft()
    if h==H-1 and w==W-1:
        print(white-dist[h][w]-1)
        sys.exit()
    for dh,dw in directions:
        nh,nw=h+dh,w+dw
        if 0<=nh<H and 0<=nw<W:
            if grid[nh][nw]=='.' and dist[nh][nw]==-1:
                dist[nh][nw]=dist[h][w]+1
                queue.append([nh,nw])

print(-1)
