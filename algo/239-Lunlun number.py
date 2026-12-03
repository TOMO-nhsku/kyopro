from collections import deque
K=int(input())

queue=deque([[1],[2],[3],[4],[5],[6],[7],[8],[9]])

for i in range(K):
    lunlun=queue.popleft()
    last=lunlun[len(lunlun)-1]
    if i+len(queue)<=K:
        lunlun_minus=lunlun.copy()
        lunlun_zero=lunlun.copy()
        lunlun_plus=lunlun.copy()
        if last!=0:
            lunlun_minus.append(last-1)
            queue.append(lunlun_minus)
        lunlun.append(last)
        queue.append(lunlun)
        if last!=9:
            lunlun_plus.append(last+1)
            queue.append(lunlun_plus)

print(*lunlun,sep='')
