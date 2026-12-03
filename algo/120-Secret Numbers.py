'''
S=input()

S_number=0

for s in S:
    if s.isdigit()==True:
        S_number=10*S_number+int(s)

print(S_number if S_number!=0 else ' ')
'''

S=input()

S_number=''

for s in S:
    if s.isdigit()==True:
        S_number=S_number+s

print(S_number)
