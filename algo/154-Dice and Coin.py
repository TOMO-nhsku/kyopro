from collections import defaultdict

N,K=map(int,input().split())

d = defaultdict(int)

for i in range(1,N+1):
    a=i
    count=0
    while a<K:
        a=a*2
        count+=1
    d[count]+=1

d_calc=list(d.items())

print(sum(item[1]/(2**item[0]) for item in d_calc)/N)
    
