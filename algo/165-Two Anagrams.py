import sys

s=list(input())
t=list(input())

s.sort()
t.sort(reverse=True)

for i in range(min(len(s),len(t))):
    if s[i]<t[i]:
        print('Yes')
        sys.exit()
    if s[i]>t[i]:
        print('No')
        sys.exit()

print('Yes' if len(s)<len(t) else 'No')

