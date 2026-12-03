#Counter,組み合わせのsum,差分を計算してprint
from collections import Counter

N=int(input())
A=list(map(int,input().split()))

ball_dict=Counter(A)

comb_sum=sum(i*(i-1)//2 for i in ball_dict.values())

for a in A:
    a_value=ball_dict[a]
    #n(n-1)/2 - (n-1)(n-2)/2 = 1-n
    print(comb_sum+1-ball_dict[a])
