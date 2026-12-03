import bisect
N,M,K=map(int,input().split())
X,Y=map(int,input().split())
A=list(map(int,input().split()))
B=list(map(int,input().split()))

A.sort()
B.sort()
budget=X+K*Y

meal=0
sum_A=[]
sum_A_i=0

for a in A:
    sum_A_i+=a
    sum_A.append(sum_A_i)
    if sum_A_i<=budget:
        meal+=1

sum_B=0
K_use=0
for i in range(M):
    K_use+=(B[i]+K-1)//K
    budget-=B[i]
    if K_use<=Y and budget>=0:
        meal=max(meal,i+1+bisect.bisect_right(sum_A,budget))
    else:
        break

print(meal)
    
