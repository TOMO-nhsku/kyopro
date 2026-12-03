N=int(input())
S=input()

color=1

for i in range(N-1):
    if S[i]!=S[i+1]:
        color+=1

print(color)
