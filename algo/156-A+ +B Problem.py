N,A,B=map(int,input().split())

if (N==1 and A!=B) or (A>B):
    print(0)

else:
    print((A+B*(N-1))-(B+A*(N-1))+1)
