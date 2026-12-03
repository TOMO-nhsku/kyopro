X,Y,L,R,A,B=map(int,input().split())

A_B=set([i for i in range(A,B)])
L_R=set([i for i in range(L,R)])
ABLR=A_B & L_R

print((B-A)*Y + (len(ABLR))*(X-Y))
