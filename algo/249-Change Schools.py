from collections import Counter

N,K=map(int,input().split())
A=list(map(int,input().split()))

c=Counter(A)
c_v=c.values()

moststudent=max(c_v)

c_c_v=Counter(c_v)

count=c_c_v[moststudent]

if moststudent-1 in c_c_v:
    count+=c_c_v[moststudent-1]

print(count)
