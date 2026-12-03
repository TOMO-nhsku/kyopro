import sys

def sum_k(k):
    return (k*(k+1))//2

S=input()

#方針：<<>>>のような中心に最大、端に最小が来るように切り分け、それぞれで計算する
#一つ前のものをstate='<','>'で管理、>から<に切り替わる時に計算

#最初の>>の処理
start=S.find('<')
count=sum_k(start)

#全て>のエッジケースの処理
if start==-1:
    print(sum_k(len(S)))
    sys.exit()

l_streek=0
g_streek=0
state=''

for s in S[start:]:
    if state=='>' and s=='<':
        #切り分けたとき、そのブロックでの総和を計算
        count+=sum_k(l_streek)+sum_k(g_streek)-min(l_streek,g_streek)
        l_streek=0
        g_streek=0
        
    if s=='<':
        state='<'
        l_streek+=1
        
    elif s=='>':
        state='>'
        g_streek+=1

#最後の<<の処理,最後が>の処理
if state=='>':
    count+=sum_k(l_streek)+sum_k(g_streek)-min(l_streek,g_streek)
else:
    count+=sum_k(l_streek)

print(count)
