'''import collections
import sys

N=int(input())
D=list(map(int,input().split()))
M=int(input())
T=list(map(int,input().split()))

D_count=collections.Counter(D)
T_count=collections.Counter(T)

for key in T_count.keys():
    if T_count[key]>D_count[key]:
        print('NO')
        sys.exit()

print('YES')
'''
s=input()
print(s[:len(s)-8])
