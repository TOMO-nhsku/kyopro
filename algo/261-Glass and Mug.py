K,G,M=map(int,input().split())

glass=0
cup=0

for _ in range(K):
    if glass==G:
        glass=0
    elif cup==0:
        cup=M
    elif G-glass>=cup:
        glass+=cup
        cup=0
    else:
        cup-=G-glass
        glass=G

print(glass,cup)
