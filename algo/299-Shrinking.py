s=input()
N=len(s)
place={}

for i in range(N):
    if not s[i] in place:
        place[s[i]]=[i]
    else:
        place[s[i]].append(i)

count=float('inf')
for key in place.keys():
    n=len(place[key])
    length=max(place[key][0],N-place[key][n-1]-1)
    for i in range(0,n-1):
        length=max(length,place[key][i+1]-place[key][i]-1)
    count=min(count,length)
print(count)

