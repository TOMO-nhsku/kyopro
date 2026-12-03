import sys
input = sys.stdin.readline

'''
def list_2(num):
    l=[int(s) for s in list(format(num, 'b'))]

def int_10(l):
    num=0
    for i in range(len(l)):
        num+=l[i]*(2**(len(l)-i-1))
    return num

def xorplus1(num):
    plus1=[(x-y)%2 for x,y in zip(list_2(num+1),list_2(num))]
    return int_10(plus1)

'''

N,Q=map(int,input().split())

A=[0]*N
A_xor=0

for _ in range(Q):
    query=input()
    if len(query)==2:
        A=[max(0,num-1) for num in A]
    else:
        _,x=map(int,query.split())
        A[x-1]+=1

    A_xor=0
    for a in A:
        A_xor=A_xor^a
    print(A_xor)

    






'''
        if A[x-1]+1>=2**(len(A_xor)):
            A_xor.append(0)
        
        A_xor=[(x-y)%2 for x,y in zip(A_xor,list_2(A[x-1]))]
        A[x-1]+=1
        A_xor=[(x+y)%2 for x,y in zip(A_xor,list_2(A[x-1]))]
        print(A_xor)
        '''
