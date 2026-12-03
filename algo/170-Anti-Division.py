import math

A,B,C,D=map(int,input().split())

#Bまでで条件を満たす個数を求めてからA-1までで条件を満たす個数をひく
def notdivide(N):
    return N-(N//C)-(N//D)+(N//math.lcm(C,D))

print(notdivide(B)-notdivide(A-1))
