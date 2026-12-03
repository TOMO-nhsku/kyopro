# Python Tips

`memo/0-memo.py` から移したもの。

## 入出力

```python
import sys
input = sys.stdin.readline

A=list(map(int,input().split()))

print('\n'.join(' '.join(map(str, l)) for l in L)) #2次元配列Lの要素を改行、空白区切りで高速出力
```

## Counter

```python
from collections import Counter
a = ['a', 'b', 'c', 'd', 'a', 'a', 'b']
c = Counter(a)  # c:{'a': 3, 'b': 2, 'c': 1, 'd': 1}

print(c.keys())  #['a', 'b', 'c', 'd']

print(c.values())  #[3, 2, 1, 1]

print(c.items())  # [('a', 3), ('b', 2), ('c', 1), ('d', 1)]
```

- `c.most_common(k)` で出現回数の多い順に上位 k 個の `(要素, 回数)` を返す。
- 存在しないキーは `c['z'] == 0`（KeyError にならない）。

## defaultdict

```python
from collections import defaultdict

d = defaultdict(int)
d["a"] += 1
print(d["a"])  # 0 + 1 = 1
```

## bisect

```python
import bisect              
bisect.bisect_left(a, x)   # aのリストに対して値xを二分探索して、左側の挿入点を返す
bisect.bisect_right(a, x)  # aのリストに対して値xを二分探索して、右側の挿入点を返す
bisect.bisect(a, x)        # bisect_right(a, x)と同様
bisect.insort_left(a, x)   # ソートされた順序に保ちつつ挿入する
bisect.insort_right(a, x)  # ソートされた順序に保ちつつ挿入する、insort_leftと似ている
bisect.insort(a, x)        # ソートされた順序に保ちつつ挿入する、insort_leftと似ている
```

- `a` はソート済みであること。
- `x` 未満の個数 = `bisect_left(a, x)`、`x` 以下の個数 = `bisect_right(a, x)`。
- `insort` は挿入が O(N) なので、大量に挿入するなら別の構造を考える。

## heapq

```python
import heapq  # heapqライブラリのimport
a = [1, 6, 8, 0, -1]
heapq.heapify(a)  # リストを優先度付きキューへ
print(a)# 出力: [-1, 0, 8, 1, 6] (優先度付きキューとなった a)
print(heapq.heappop(a))  # 最小値の取り出し
# 出力: -1 (a の最小値)
print(a)
# 出力: [0, 1, 8, 6] (最小値を取り出した後の a)
heapq.heappush(a, -2)  # 要素の挿入
print(a)
# 出力: [-2, 0, 1, 8, 6]  (-2 を挿入後の a)
```

- 最小ヒープのみ。最大値を取りたいときは符号を反転して入れる。
- タプルを入れると先頭要素から順に比較される（ダイクストラの `(距離, 頂点)`）。

## 提出前チェックリスト（tomoの失敗パターン対応）

### TLE対策

- [ ] `import sys; input = sys.stdin.readline` を常にテンプレに入れる
- [ ] 計算量を見積もる。10^8を超えたら通らないと判断する
- [ ] `in` 判定は `list` ではなく `set` / `dict`
- [ ] 文字列連結は `''.join()`
- [ ] それでも重ければ PyPy または Codon で再提出（CPythonのままにしない）

### RE対策

- [ ] 0-indexed / 1-indexed の混在を確認
- [ ] 配列外参照（N-1, N+1 の境界）
- [ ] 再帰は `sys.setrecursionlimit(10**7)`、深いならBFS/明示スタックに置き換える

### WA対策

- [ ] サンプルを全部通す（1つだけ通して出さない）
- [ ] N=1、最大値、全部同じ値、の3つを手で確認してから提出
