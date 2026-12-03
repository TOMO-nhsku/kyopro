N,M=map(int,input().split())
A=list(map(int,input().split()))
B=list(map(int,input().split()))
'''
count_1=0
count_2=0
A_2=A_1.copy()

for i,b in enumerate(B):
    if (A_1[i]+A_1[i+1])%M!=b:
        A_1[i+1]+=1
        count_1+=1

for i in range(N-2,-1,-1):
    if (A_2[i]+A_2[i+1])%M!=B[i]:
        A_2[i]+=1
        count_2+=1

print(min(count_1,count_2))
'''

A_1=0
count_1=abs(A_1-A[0])

for i,b in enumerate(B):
    A_1=(A_1+b)%M
    count_1+=abs(A[i+1]-A_1)

A_2=1
count_2=abs(A_2-A[0])

for i,b in enumerate(B):
    A_2=(A_2+b)%M
    count_2+=abs(A[i+1]-A_2)

print(min(count_1,count_2))
