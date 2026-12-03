# 典型パターン集

`memo/0-memo.py` から移したもの。ライブラリ化するほどではなく、問題ごとに書き換えて使う型。

## BFS（グリッド最短距離）

```python
from collections import deque

R, C = map(int, input().split())
sy, sx = map(int, input().split())
gy, gx = map(int, input().split())

sy, sx = sy - 1, sx - 1
gy, gx = gy - 1, gx - 1

maze = [input() for _ in range(R)]


dist = [[-1] * C for _ in range(R)]# 未訪問を-1とした距離管理配列（兼 訪問済みフラグ）
dist[sy][sx] = 0

queue = deque([[sy, sx]])# キューの初期化（スタート地点を追加）

directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

while queue:
    y, x = queue.popleft()# キューの先頭から現在の座標を取り出す (O(1))
    
    if y == gy and x == gx:# ゴールに到達したら探索終了
        print(dist[y][x])
        break

    for dy, dx in directions:
        ny, nx = y + dy, x + dx
        
        if 0 <= ny < R and 0 <= nx < C:
            if maze[ny][nx] == '.' and dist[ny][nx] == -1:
                dist[ny][nx] = dist[y][x] + 1# 距離を「現在のマスの距離 + 1」で更新
                queue.append([ny, nx])# 次の探索候補としてキューの末尾に追加
```

- `input = sys.stdin.readline` を使うときは `maze` の各行に改行が残る。`input().rstrip()` にするか、`nx < C` の範囲チェックで改行文字に触れないことを確認する。

## 尺取り法

区間和が `K` 未満になる区間 `[l, r)` の個数を数える例（`a` は非負）。

```python
count=0
r=0
current_sum=0

for l in range(N):
    while r!=N and current_sum+a[r]<K:
        current_sum+=a[r]
        r+=1

    count+=r-l
    current_sum-=a[l]

print(count)
```

- `r == l` のまま `current_sum -= a[l]` すると負になる。`a[l] >= K` があり得る問題では `if r == l: r += 1` のような処理が要るか確認する。

## bit 全探索

Yes/No を2進数で表現し、`(i >> j) & 1` で j 番目のフラグを確認する。

```python
money = 300
item = (("みかん", 100), ("りんご", 200), ("ぶどう", 300))
n = len(item)
for i in range(2 ** n):
    bag = []
    print("pattern {}: ".format(i), end="")
    for j in range(n):  # このループが一番のポイント
        if ((i >> j) & 1):  # 順に右にシフトさせ最下位bitのチェックを行う
            bag.append(item[j][0])  # フラグが立っていたら bag に果物を詰める
    print(bag)
```

## 再帰全探索

長さ `N` の `a`/`b`/`c` からなる文字列を辞書順に全列挙する。

```python
import sys
sys.setrecursionlimit(10**6)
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
```

- 単純な直積なら `itertools.product(abc, repeat=N)` でも書ける。
