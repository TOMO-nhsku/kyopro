N=int(input())
A=list(map(int,input().split()))

count=1

for a in A:
    if a%2==0:
        count=count*2

print(3**N-count)
