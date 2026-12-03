S=list(input())
count=0
for s in S:
    if s=='o':
        count+=1

print('odd' if count%2==1 else 'even')
