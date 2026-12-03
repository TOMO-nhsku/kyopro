S=input()

black_sum=0
count=0

for s in S:
    if s=='B':
        black_sum+=1
    else:
        count+=black_sum

print(count)
