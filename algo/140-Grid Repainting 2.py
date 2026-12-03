import sys

H,W=map(int,input().split())

grid=[]

for _ in range(H):
    s=input()
    grid.append(list(s))

delta=[(1,0),(-1,0),(0,1),(0,-1)]

for x in range(H):
    for y in range(W):

        if grid[x][y]=='#':
            state=0
            
            for dx,dy in delta:
                nx,ny=x+dx,y+dy
                if 0<=nx<H and 0<=ny<W:
                    if grid[nx][ny]=='#':
                        state=1

            if state==0:
                print('No')
                sys.exit()

print('Yes')
                        
                    
