N=input()

num=['3','5','7']

def dfs(A,B,I):
    if len(A)==I:
        if int(A)<=int(N) and ('3' in A) and ('5' in A) and ('7' in A):
            B.append(A)
        return
    for n in num:
        A+=n
        dfs(A,B,I)
        A=A[:-1]

C=[]
for i in range(1,len(N)+1):
    dfs('',C,i)
print(len(C))
