N=int(input())
A=list(map(int,input().split()))

log=[0,0]

for i in range(2,1001):
    gcd=0
    for a in A:
        if a%i==0:
            gcd+=1
    if log[1]<gcd:
        log=[i,gcd]

print(log[0])
