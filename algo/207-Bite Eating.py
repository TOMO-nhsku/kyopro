N,L=map(int,input().split())

applepie=N*(L-1)+N*(N+1)//2

if L+N-1<0:
    print(applepie-(L+N-1))

elif L>0:
    print(applepie-L)

else:
    print(applepie)
