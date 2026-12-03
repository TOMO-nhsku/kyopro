N,K=map(int,input().split())
p=list(map(int,input().split()))

sum_K=sum(p[:K])+K
sum_K_max=sum_K

for i in range(K,N):
    sum_K+=p[i]-p[i-K]
    sum_K_max=max(sum_K_max,sum_K)

print(sum_K_max/2)
