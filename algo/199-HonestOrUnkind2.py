N=int(input())

com=[[] for _ in range(N)]

for i in range(N):
    A=int(input())
    for _ in range(A):
        x,y=map(int,input().split())
        com[i].append([x-1,y])
        
trueman=0

for i in range(2**N):
    state=0
    true=set()
    false=set()
    for j in range(N):
        if ((i>>j)&1):
            true.add(j)
        else:
            false.add(j)
    for t in true:
        true_2=set()
        false_2=set()  
        for comment in com[t]:
            if comment[1]==1:
                true_2.add(comment[0])
            else:
                false_2.add(comment[0])

        if not((true>=true_2)and(false>=false_2)):
            state=1
            
    if state==0:
        trueman=max(trueman,len(true))

print(trueman)
