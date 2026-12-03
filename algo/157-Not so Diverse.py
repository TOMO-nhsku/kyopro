from collections import Counter

N,K=map(int,input().split())
A=list(map(int,input().split()))

ball=Counter(A)

ball_num=list(ball.values())

ball_num.sort(reverse=True)

print(sum(ball_num[K:]))

