N=int(input())
h=list(map(int,input().split()))

height=0
count=0

for flower in h:
    if flower>height:
        count+=flower-height
    height=flower

print(count)
