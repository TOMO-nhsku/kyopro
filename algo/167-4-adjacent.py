N=int(input())
a=list(map(int,input().split()))

odd=0
even_single=0
even_double=0

for a_i in a:
    if a_i%2!=0:
        odd+=1
    elif (a_i/2)%2!=0:
        even_single+=1
    else:
        even_double+=1


if even_single==0:
    if odd-even_double<=1:
        print('Yes')
    else:
        print('No')

else:
    if odd-even_double<=0:
        print('Yes')
    else:
        print('No')
