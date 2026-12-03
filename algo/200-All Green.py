D,G=map(int,input().split())

pronum=[]
sumscore=[]

for i in range(D):
    p,c=map(int,input().split())
    pronum.append(p)
    sumscore.append(100*(i+1)*p+c)

num_min=float('inf')

for i in range(2 ** D):
    num=0
    score=0
    rest=[]
    for j in range(D):
        if ((i>>j)&1):
            score+=sumscore[j]
            num+=pronum[j]
        else:
            rest.append(j)

    rest.reverse()

    for r in rest:
        for j in range(pronum[r]):
            if score>=G:
                break
            score+=100*(r+1)
            num+=1

    num_min=min(num_min,num)

print(num_min)
        
        
