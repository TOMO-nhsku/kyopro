H,W=map(int,input().split())

S=[]
S_print=[[] for _ in range(H)]

for _ in range(H):
    S_i=input()
    S.append(list(S_i))


for i in range(H):
    for j in range(W):
        if S[i][j]=='#':
            S_print[i].append('#')
            continue

        if H==1 and W==1:
            S_check=[]

        if H==1 and W!=1:
            if j==0:
                S_check=[S[0][1]]

            if j!=0 and j!=W-1:
                S_check=[S[0][j-1],S[0][j+1]]

            if j==W-1:
                S_check=[S[0][W-2]]          
            
        if H!=1 and W==1:
            if i==0:
                S_check=[S[1][0]]

            if i!=0 and i!=H-1:
                S_check=[S[i-1][0],S[i+1][0]]

            if i==H-1:
                S_check=[S[H-2][0]]
        
        if H!=1 and W!=1:
            if i==0 and j==0:
                S_check=[S[0][1],S[1][0],S[1][1]]

            if i==0 and j!=0 and j!=W-1:
                S_check=[S[0][j-1],S[0][j+1],S[1][j-1],S[1][j],S[1][j+1]]

            if i==0 and j==W-1:
                S_check=[S[0][W-2],S[1][W-2],S[1][W-1]]

            if i!=0 and i!=H-1 and j==0:
                S_check=[S[i-1][0],S[i-1][1],S[i][1],S[i+1][0],S[i+1][1]]

            if i!=0 and i!=H-1 and j!=0 and j!=W-1:
                S_check=[S[i-1][j-1],S[i-1][j],S[i-1][j+1],S[i][j-1],S[i][j+1],S[i+1][j-1],S[i+1][j],S[i+1][j+1]]

            if i!=0 and i!=H-1 and j==W-1:
                S_check=[S[i-1][W-2],S[i-1][W-1],S[i][W-2],S[i+1][W-2],S[i+1][W-1]]

            if i==H-1 and j==0:
                S_check=[S[H-2][0],S[H-2][1],S[H-1][1]]

            if i==H-1 and j!=0 and j!=W-1:
                S_check=[S[H-1][j-1],S[H-2][j-1],S[H-2][j],S[H-2][j+1],S[H-1][j+1]]

            if i==H-1 and j==W-1:
                S_check=[S[H-1][W-2],S[H-2][W-2],S[H-2][W-1]]

        S_print[i].append(sum(1 for s in S_check if s=='#'))

for s in S_print:
    print(*s,sep='')
