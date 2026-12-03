H,W=map(int,input().split())

grid=[]

for _ in range(H):
    a_i=list(input())
    if '#' in a_i:
        grid.append(a_i)

column=[]

for i in range(W):
    if not all(line[i]=='.' for line in grid):
        column.append(i)

for line in grid:
    print_line=[line[i] for i in column]
    print(*print_line,sep='')
