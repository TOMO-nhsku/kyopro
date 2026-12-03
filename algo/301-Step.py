N=int(input())
A=list(map(int,input().split()))

height=A[0]
step=0

for i in range(1,N):
    if height>A[i]:
        step+=height-A[i]
    else:
        height=A[i]

print(step)
