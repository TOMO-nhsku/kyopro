import sys

S=input()

for start in range(len(S)):
    for end in range(start,len(S)):
        if S[:start]+S[end:]=='keyence':
            print('YES')
            sys.exit()

print('NO')
