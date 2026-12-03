import sys
A,B,C,D=input()
a=int(A)
b=int(B)
c=int(C)
d=int(D)

if a+b+c+d==7:
    print(A+'+'+B+'+'+C+'+'+D+'=7')
    sys.exit()

if a+b+c-d==7:
    print(A+'+'+B+'+'+C+'-'+D+'=7')
    sys.exit()

if a+b-c+d==7:
    print(A+'+'+B+'-'+C+'+'+D+'=7')
    sys.exit()

if a+b-c-d==7:
    print(A+'+'+B+'-'+C+'-'+D+'=7')
    sys.exit()

if a-b+c+d==7:
    print(A+'-'+B+'+'+C+'+'+D+'=7')
    sys.exit()

if a-b+c-d==7:
    print(A+'-'+B+'+'+C+'-'+D+'=7')
    sys.exit()

if a-b-c+d==7:
    print(A+'-'+B+'-'+C+'+'+D+'=7')
    sys.exit()

if a-b-c-d==7:
    print(A+'-'+B+'-'+C+'-'+D+'=7')
    sys.exit()

