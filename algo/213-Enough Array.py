N,K=map(int,input().split())
a=list(map(int,input().split()))

#尺取りでK未満の数を数えて、全体の数から引く
#1→1、2→3、3→6 1/2(n+1)n

count=0
r=0
current_sum=0

for l in range(N):
    while r!=N and current_sum+a[r]<K:
        current_sum+=a[r]
        r+=1

    count+=r-l
    current_sum-=a[l]

print((N*(N+1))//2 - count)
