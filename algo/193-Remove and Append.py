import sys
input = sys.stdin.readline

N,Q=map(int,input().split())
P=list(map(int,input().split()))

a=[]

for _ in range(Q):
    a_i=int(input())
    a.append(a_i)
    P.append(a_i)


P_2=set(P)-set(a)
P_ans=[]

for p in P:
    if p in P_2:
        P_ans.append(p)

a_set=set(a)
a.reverse()
a_ans=[]

for a_i in a:
    if a_i in a_set:
        a_ans.append(a_i)
        a_set.remove(a_i)

a_ans.reverse()

print(*P_ans,*a_ans)
