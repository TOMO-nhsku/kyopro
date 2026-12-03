N=int(input())
A=list(map(int,input().split()))

state=''
count=1

for i in range(N-1):
    if A[i]<A[i+1]:
        if state=='minus':
            count+=1
            state=''
        else:
            state='plus'
        
    if A[i]>A[i+1]:
        if state=='plus':
            count+=1
            state=''
        else:
            state='minus'
        
print(count)

    
