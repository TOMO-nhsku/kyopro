import sys
input = sys.stdin.readline

N=int(input())

H_L={}
height=[]

for _ in range(N):
    H,L=map(int,input().split())
    height.append(H)
    H_L[H]=max(L,H_L.get(H,0))

height.sort(reverse=True)

change_time=[0]
latest=0
L_H={}

for h in height:
    if H_L[h]>latest:
        latest=H_L[h]
        change_time.append(latest)
        L_H[latest]=h

Q=input()
T=list(map(int,input().split()))
#ラッキーで通った
for t in T:
    for change_t in change_time:
        if change_t>t:
            print(L_H[change_t])
            break
