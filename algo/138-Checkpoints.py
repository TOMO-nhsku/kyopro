N,M=map(int,input().split())

students=[]
checkpoints=[]

for _ in range(N):
    a,b=map(int,input().split())
    students.append([a,b])

for _ in range(M):
    c,d=map(int,input().split())
    checkpoints.append([c,d])



for student in students:
    index=0
    dist=float('inf')
    
    for i in range(M):
        if (abs(student[0]-checkpoints[i][0]) + abs(student[1]-checkpoints[i][1]))<dist:
            dist=abs(student[0]-checkpoints[i][0]) + abs(student[1]-checkpoints[i][1])
            index=i+1

    print(index)
            
    
