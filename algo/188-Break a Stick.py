import sys
N=int(input())
L=list(map(int,input().split()))

l=sum(L)

l_0=0

for l_i in L:
    if l_0+l_i>=(l+1)//2:
        print(min(l_0+l_i-(l-(l_0+l_i)),l-2*l_0))
        sys.exit()
    l_0+=l_i
