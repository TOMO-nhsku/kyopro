N=int(input())

change=0

for _ in range(N):
    A,B,S=input().split()
    if S=='keep':
        change+=int(B)-int(A)

print(change)
