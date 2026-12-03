import sys

N,K,P,R = map(int, input().split())
patterns = [input().strip() for _ in range(P)]
one_pattern=['.']*N
under_pattern=['0']*N
under_pattern=''.join(under_pattern)
middle_pattern=''.join(one_pattern)

printer=[]
for k in range(K):
    if k<N:
        one_pattern[k]='1'
        printer.append(''.join(one_pattern))
        one_pattern[k]='.'
    elif k==K-1:
        printer.append(under_pattern)
    else:
        printer.append(middle_pattern)
print('\n'.join(printer))
sys.stdout.flush()

printer=[]
for _ in range(R):
    request = int(input())
    if request == -1:
        sys.exit()
    printer.append('32')
    for i in range(N):
        if patterns[request][i]=='0':
            printer.append(' '.join([str(i),str(K-1)]))
print('\n'.join(printer))
sys.stdout.flush()
