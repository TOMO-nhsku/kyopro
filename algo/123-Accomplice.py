import sys
input=sys.stdin.readline

N,D=map(int,input().split())

'''
#人が入ってくる度に前の人と被っている時間を数える→O(N^2)でTLE
count=0
stay=[]

for i in range(N):
    S,T=map(int,input().split())
    for person in stay:
        #被っている時間を数える
        count+=max(0,min(T,person[1])-max(S,person[0])-D+1)
    stay.append((S,T))

print(count)
'''

stay=[0]*(10**6)
count=0
staypeople=0

for _ in range(N):
    S,T=map(int,input().split())
    stay[S-1]+=1
    stay[max(T-D,S-1)]-=1

for s in stay:
    staypeople+=s
    count+=staypeople*(staypeople-1)

print(count//2)
    
