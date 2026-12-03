import sys

S = input()
K = int(input())

for i in range(min(len(S), K)):
    if S[i] != '1':
        print(S[i])
        sys.exit()

print(1)
