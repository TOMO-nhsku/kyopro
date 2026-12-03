import sys
R,C=map(int,input().split())
sy,sx=map(int,input().split())
gy,gx=map(int,input().split())

maze=[]

for _ in range(R):
    c=list(input())
    maze.append(c)

maze[gy-1][gx-1]='G'

point=[[sy-1,sx-1]]
next_point=[]
action=0
move=[[1,0],[-1,0],[0,1],[0,-1]]
state=0

while state!=1:
    action+=1
    for now in point:
        for step in move:
            if 0<=now[0]+step[0]<=R-1 and 0<=now[1]+step[1]<=C-1:
                if maze[now[0]+step[0]][now[1]+step[1]]=='.':
                    maze[now[0]+step[0]][now[1]+step[1]]=action
                    next_point.append([now[0]+step[0],now[1]+step[1]])
                if maze[now[0]+step[0]][now[1]+step[1]]=='G':
                    print(action)
                    for road in maze:
                        print(*road,sep='')
                    sys.exit()

    point=[p for p in next_point]
    next_point=[]
    
        
                
