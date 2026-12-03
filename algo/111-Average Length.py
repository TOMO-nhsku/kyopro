import itertools
import math

N=int(input())

place=[]

for _ in range(N):
  x,y=map(int,input().split())
  place.append([x,y])
  
p_list = list(itertools.combinations(place, 2))
length = sum(math.sqrt((s[0][0]-s[1][0])**2 + (s[0][1]-s[1][1])**2) for s in p_list)

print((N-1)*length/math.comb(N,2))

