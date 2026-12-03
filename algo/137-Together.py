N=int(input())
a=list(map(int,input().split()))

value=[0 for _ in range(10**5 + 7)]

for a_i in a:
    value[a_i-1]+=1
    value[a_i]+=1
    value[a_i+1]+=1

print(max(value))
