N,Q=map(int,input().split())
L=list(map(int,input().split()))
R=list(map(int,input().split()))

R_min=[]
r_min=float('inf')

for r in R:
    r_min=min(r,r_min)
    R_min.append(r_min)

L_min=[]
l_min=float('inf')

for i in range(N-2,-1,-1):
    l_min=min(L[i],l_min)
    L_min.append(l_min)

L_min.reverse()

for _ in range(Q):
    s,t=map(int,input().split())
    if s<t:
        print(min(R[s-1],L[s-2]+R_min[s-1]))
    elif s!=N:
        print(min(L[s-2],R[s-1]+L_min[s-2]))
    else:
        print(L[s-2])
