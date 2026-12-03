N,T=map(int,input().split())
t=list(map(int,input().split()))

time=0

for i in range(N-1):
    time+=min(T,t[i+1]-t[i])

time+=T

print(time)
