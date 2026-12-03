import sys
from collections import Counter
S=input()
T=input()

s_t={}

for i in range(len(S)):
    if S[i] in s_t:
        if s_t[S[i]]!=T[i]:
            print('No')
            sys.exit()
    else:
        s_t[S[i]]=T[i]

t_s={}

for i in range(len(T)):
    if T[i] in t_s:
        if t_s[T[i]]!=S[i]:
            print('No')
            sys.exit()
    else:
        t_s[T[i]]=S[i]

print('Yes')
