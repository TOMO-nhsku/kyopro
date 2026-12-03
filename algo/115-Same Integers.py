A,B,C=map(int,input().split())

A,B,C=sorted([A,B,C])
before=0

if (C-A)%2 == 0 and (C-B)%2 != 0:
    A,C,before=A+1,C+1,1
elif (C-A)%2 != 0 and (C-B)%2 == 0:
    B,C,before=B+1,C+1,1
    
    
if (C-A)%2 == 0:
    print((C-A)//2 + (C-B)//2 + before)

elif (C-A)%2!=0:
    print((C-A)//2 + (C-B)//2 + 1 +before)

