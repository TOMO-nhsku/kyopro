N=int(input())
abc=['a','b','c']
def dfs(A):
    if len(A)==N:
        print(*A,sep='')
        return
    for char in abc:
        A.append(char)
        dfs(A)
        A.pop()
dfs([])
