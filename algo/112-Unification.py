S=input()

N=len(S)
place=0

while place+1<len(S):
  if S[place]==S[place+1]:
    place+=1
  else:
    S=S[:place]+S[place+2:]
    place=max(0,place-1)

print(N-len(S))
