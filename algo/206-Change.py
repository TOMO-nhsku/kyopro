N=int(input())
A=map(int,input().split())

coin1=0
coin10=0
coin100=0

for a in A:
    coin100+=((10**5-a)%1000)//100
    coin10+=((10**5-a)%100)//10
    coin1+=(10**5-a)%10

print(coin1,coin10,coin100)
