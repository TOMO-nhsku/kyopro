N=int(input())
S=list(input())
T=[]
for s in S:
    if s=='A':
        T.append('Alpha')
    if s=='B':
        T.append('Bravo')
    if s=='C':
        T.append('Charlie')

print(*T)
