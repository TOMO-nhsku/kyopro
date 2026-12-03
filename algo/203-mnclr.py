S=list(input())

SO=[S[0]]

for i in range(len(S)-1):
    SO.append('o')
    SO.append(S[i+1])

print(*SO,sep='')
