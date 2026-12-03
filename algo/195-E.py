import sys
input = sys.stdin.readline

T=int(input())

'''
for _ in range(T):
    N=int(input())
    A=[]
    B=[]
    
    for _ in range(N):
        a,b=map(int,input().split())
        A.append(a)
        B.append(b)
    
    A_min=min(A)
    price=0
    coupon=0
    for i in range(N):
        if A[i]<=B[i]+A_min
            price+=A[i]
            coupon+=1
        else:
            price+=A[i]
            coupon-=1

    print(min())
'''
for _ in range(T):
    N=int(input())
    dis=[]
    A=[]
    
    for _ in range(N):
        a,b=map(int,input().split())
        dis.append(a-b)
        A.append(a)

    A_min=min(A)
    dis.sort()
    dis_line=N
    for i in range(len(dis)):
        if dis[i]>A_min:
            dis_line=i
            break
    dis_line=(dis_line+1)//2
    print(sum(A)-sum(dis[dis_line+1:])+A_min*max(0,N-2*dis_line-2))
    
