N=int(input())

num=1

for i in range(1,N+1):
  num=(num*i)%1000000007
  
print(num)
  
