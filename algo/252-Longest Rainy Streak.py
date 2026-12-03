N=int(input())
S=list(input())

streak=0
log=0

for s in S:
    if s=='S':
        log=max(log,streak)
        streak=0
    if s=='R':
        streak+=1
        log=max(log,streak)

print(log)

        
