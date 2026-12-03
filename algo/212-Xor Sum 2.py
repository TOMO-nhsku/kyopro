'''
N=int(input())
A=list(map(int,input().split()))

r=0
XOR=0
SUM=0
count=0

for l in range(N):
    count+=r-l
    for i in range(r,N):
        XOR=XOR^A[i]
        SUM+=A[i]
        r=max(i,l+1)
        if XOR==SUM:
            count+=1
        else:
            XOR=XOR^A[i]
            SUM-=A[i]
            r-=1
            break
        
    XOR=XOR^A[l]
    SUM-=A[l]
    
        
print(count)
'''
import sys
input = sys.stdin.readline

N = int(input())
A = list(map(int, input().split()))

ans = 0
r = 0
current_sum = 0  # 現在の区間の和（XOR和と常に等しい）

for l in range(N):
    # r が配列の範囲内で、かつ次に A[r] を追加しても条件を満たす間は r を進める
    while r < N and (current_sum ^ A[r]) == (current_sum + A[r]):
        current_sum += A[r]
        r += 1
    
    # 限界まで進んだので、条件を満たす区間の数 (r - l) を加算
    ans += r - l
    
    # 左端 l を進める準備として、現在の l の要素を和から引く
    current_sum -= A[l]

print(ans)
