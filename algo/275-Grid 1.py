H,W=map(int,input().split())

grid=[]
mod=10**9+7

for _ in range(H):
    grid.append(list(input()))

grid[0][0]=1

for i in range(1,W):
    if grid[0][i]=='#':
        grid[0][i]=0
    else:
        grid[0][i]=grid[0][i-1]

for i in range(1,H):
    if grid[i][0]=='#':
        grid[i][0]=0
    else:
        grid[i][0]=grid[i-1][0]

for i in range(1,H):
    for j in range(1,W):
        if grid[i][j]=='#':
            grid[i][j]=0
        else:
            grid[i][j]=(grid[i-1][j]+grid[i][j-1])%mod

print(grid[H-1][W-1])
