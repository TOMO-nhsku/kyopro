S=list(input())

if S[len(S)-1]=='e':
    S.append('r')
else:
    S.append('er')

print(*S,sep='')
