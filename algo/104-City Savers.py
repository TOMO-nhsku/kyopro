N=int(input())
A=list(map(int,input().split()))
B=list(map(int,input().split()))

nokotta_hero=0
taosita_enemy=0
taosita_enemy_sum=0

for i in range(N):
    taosita_enemy=min(nokotta_hero+B[i],A[i])
    nokotta_hero=min(nokotta_hero+B[i]-taosita_enemy,B[i])
    
    taosita_enemy_sum+=taosita_enemy

taosita_enemy_sum+=min(nokotta_hero,A[N])

print(taosita_enemy_sum)
