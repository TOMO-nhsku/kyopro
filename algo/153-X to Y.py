import sys
input = sys.stdin.readline
'''
def Nshin(N,target):
    out=[]
    while target!=0:
        out.append(target%K)
        target=target//K
    return out

T=int(input())

for _ in range(T):
    X,Y,K=map(int,input().split())

    X_K=Nshin(K,X)
    Y_K=Nshin(K,Y)
    Xklen=len(X_K)
    Yklen=len(Y_K)

    sameindex=0

    for i in range(min(Xklen,Yklen)):
        if X_K[Xklen-1-i]!=Y_K[Yklen-1-i]:
            break
        else:
            sameindex+=2

    print(Xklen+Yklen-sameindex)
'''
T = int(input())

for _ in range(T):
    X, Y, K = map(int, input().split())
    
    ans = 0
    while X != Y:
        if X > Y:
            X //= K
        else:
            Y //= K
        ans += 1
        
    print(ans)
        

