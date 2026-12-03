N,K=map(int,input().split())

L=[]
def iak(A):
    if A==[]:
        return 0
    SUM=0
    for i in range(len(A)):
        SUM+=(N-i)*A[i]
    return SUM

def dfs(A):
    score=iak(A)
    if score>K:
        return
    if len(A)==N-1:
        ans=A+[K-score]
        ans.reverse()
        L.append(ans)
        return
    for i in range((K-score)//(N-len(A))+1):
        A.append(i)
        dfs(A)
        A.pop()

dfs([])
L.sort()

print('\n'.join(' '.join(map(str, l)) for l in L))
