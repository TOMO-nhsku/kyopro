import math

N,X=map(int,input().split())
x=list(map(int,input().split()))

dist=abs(x[0]-X)

for x_i in x:
    dist=math.gcd(dist,abs(x_i-X))

print(dist)
