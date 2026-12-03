from functools import cmp_to_key
import sys
input = sys.stdin.readline
T=int(input())

def f(a,b):
    #傾きの大小を比較する関数
    #a=(x_a,y_a),b=(x_a,x_b)に対してaよりbの傾きが高いなら負、低いなら正を返す
    return a[1]*b[0] - a[0]*b[1]

K=cmp_to_key(f)
for _ in range(T):
    N=int(input())
    left=[]
    right=[]
    up=0
    down=0

    for _ in range(N):
        X,Y=map(int,input().split())
        if X==0:
            if Y>0:
                up+=1
            else:
                down+=1
        elif X>0:
            right.append((X,Y))
        else:
            left.append((X,Y))

    #傾きでソート
    left.sort(key=K)
    right.sort(key=K)

    max_star=0
    j=0
    L=len(left)
    R=len(right)

    #右でunderに入るものを確認しつつ左のそれぞれの線での分割による星の数をカウント
    for i in range(L):
        while j<R and f(left[i],right[j])<0:
            j+=1
        under=(L-i)+j+down
        max_star=max(max_star,under,N-under+1)

    #さっきの逆
    j=0
    for i in range(R):
        while j<L and f(right[i],left[j])<0:
            j+=1
        under=(i+1)+(L-j)+down
        max_star=max(max_star,under,N-under+1)

    #x=0の確認
    if up!=0 or down!=0:
        max_star=max(max_star,max(L,R)+up+down)

    print(max_star)
    
