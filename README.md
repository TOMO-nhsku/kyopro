# kyopro

AtCoder（Python / PyPy 提出）用の自作ライブラリと解答置き場。

## フォルダ構成

```
kyopro/
├── lib/            ライブラリ本体（1ファイル1機能・自分で書く）
├── notes/          パターン集・Python Tips・提出前チェックリスト
├── tests/          pytest のテスト（愚直解とのランダム比較）
├── tools/          補助スクリプト（スニペット生成）
├── .vscode/        VS Code 用スニペット（tools から自動生成）
├── algo/           問題ごとの解答（NNN-問題名.py）
├── heuli/          ヒューリスティック系の解答
├── memo/           分割前の元ファイル（不要になったら削除してよい）
├── template.py     提出用テンプレート
└── CLAUDE.md       Claude に作業を頼むときのルール
```

VS Code では **`kyopro/` フォルダごと開く**こと（`algo/` だけを開くとスニペットが効かない）。

---

## 初回セットアップ

```sh
cd ~/Documents/kyopro
python3 -m venv .venv
.venv/bin/pip install pytest
```

`.venv/` は git に入らないので、別の PC で clone したときもこれを1回実行する。

---

## 問題を解く手順

### 1. 解答ファイルを作る

テンプレートをコピーして `algo/` に置く。番号は通し番号、後ろは問題名。

```sh
cp template.py "algo/312-Range Sum Query.py"
```

[template.py](template.py) の中身:

```python
import sys
input = sys.stdin.readline
# library: https://github.com/TOMO-nhsku/kyopro/tree/main/lib
```

> `sys.stdin.readline` は末尾の改行 `\n` が残る。数値は `int()` が無視してくれるが、
> **文字列を読むときは `input().rstrip()`** にする。

### 2. ライブラリを貼る（スニペット）

エディタでファイル名（prefix）を打って Tab / Enter。lib のコードがそのまま展開される。

| prefix | 中身 | 主な使い方 |
|---|---|---|
| `union_find` | `UnionFind` | 連結判定・グループのサイズ |
| `dijkstra` | `dijkstra` | 非負の重みの単一始点最短路 |
| `segtree` | `SegTree` | 1点更新・区間の和/min/max など |
| `prime` | `prime` | 1つの数の素数判定 |
| `sieve` | `sieve_of_eratosthenes`, `segment_sieve` | 素数の一覧・区間内の素数 |
| `binom` | `make_tables`, `cmb` | nCk mod p |

### 3. サンプルで動かす

問題ページのサンプル入力をコピーしてから:

```sh
pbpaste | python3 "algo/312-Range Sum Query.py"
```

ファイルに保存しておく場合:

```sh
python3 "algo/312-Range Sum Query.py" < in.txt
```

### 4. 提出前チェック

[notes/python-tips.md](notes/python-tips.md) の「提出前チェックリスト」を見る。特に:

- サンプルを**全部**通したか
- N=1・最大値・全部同じ値 を手で確認したか
- 計算量が 10^8 を超えていないか（重ければ PyPy で出す）
- デバッグ用の `print` が残っていないか

### 5. コミット

```sh
git add "algo/312-Range Sum Query.py"
git commit -m "312 Range Sum Query"
```

---

## ライブラリの使用例

### Union-Find — [lib/union_find.py](lib/union_find.py)

```python
N, M = map(int, input().split())
uf = UnionFind(N)
for _ in range(M):
    a, b = map(int, input().split())
    uf.union(a - 1, b - 1)          # 1-indexed → 0-indexed

uf.find(0) == uf.find(3)            # 同じグループか
uf.size(0)                          # 0 が属するグループの人数
len({uf.find(i) for i in range(N)}) # グループの数
```

### ダイクストラ — [lib/dijkstra.py](lib/dijkstra.py)

隣接リストは **`graph[u] = [(コスト, 行き先), ...]`** の順（逆にしないこと）。

```python
N, M = map(int, input().split())
graph = [[] for _ in range(N)]
for _ in range(M):
    a, b, c = map(int, input().split())
    graph[a - 1].append((c, b - 1))
    graph[b - 1].append((c, a - 1))   # 無向グラフなら両方向

dist = dijkstra(0, N, graph)
ans = dist[N - 1]
print(ans if ans != float('inf') else -1)   # 到達不能は inf
```

### セグメント木 — [lib/segtree.py](lib/segtree.py)

`SegTree(op, e, 初期配列)`。区間はすべて **0-indexed の半開区間 `[l, r)`**。

```python
st = SegTree(lambda a, b: a + b, 0, A)          # 区間和
st = SegTree(min, float('inf'), A)              # 区間 min
st = SegTree(max, -float('inf'), A)             # 区間 max
st = SegTree(lambda a, b: a ^ b, 0, A)          # 区間 xor

st.prod(l, r)      # op(A[l], ..., A[r-1])
st.set(p, x)       # A[p] = x
st.get(p)          # A[p]
st.all_prod()      # 全体
st.set(p, st.get(p) + x)   # A[p] += x

# 1-indexed の「l から r まで（両端含む）」は prod(l-1, r)
```

`max_right(l, f)`（f が True のまま伸ばせる最大の r）は**未実装**。
実装したら `.venv/bin/python -m pytest tests/test_segtree.py -k max_right` で確認する。

### 素数判定 — [lib/prime.py](lib/prime.py)

```python
prime(97)   # True
```

1回あたり O(√N)。10^12 程度まで、回数が少ないときに使う。

### 篩 — [lib/sieve.py](lib/sieve.py)

```python
is_p = sieve_of_eratosthenes(10**6)        # is_p[i] が i の素数判定
primes = [i for i, f in enumerate(is_p) if f]

seg = segment_sieve(a, b)                  # seg[i] が (a + i) の素数判定
```

### 二項係数 — [lib/binom.py](lib/binom.py)

```python
MOD = 998244353
fac, ifac = make_tables(MOD, 2 * 10**5)    # 使う n の最大値までテーブルを作る（1回だけ）
cmb(n, k, MOD, fac, ifac)                  # nCk mod MOD
```

- MOD は素数かつテーブルの n より大きいこと。
- 0 ≤ k ≤ n で呼ぶこと（範囲外を渡すとでたらめな値が返る。現状の仕様）。

---

## notes の使い方

- [notes/patterns.md](notes/patterns.md) — BFS・尺取り・bit 全探索・再帰全探索。毎回書き換えて使う「型」。
- [notes/python-tips.md](notes/python-tips.md) — 入出力・Counter・defaultdict・bisect・heapq と提出前チェックリスト。

ライブラリ化するほどではない書き方は notes に、そのまま貼って使えるものは lib に置く。

---

## ライブラリを直す・増やす手順

例: `lib/fenwick.py` を新しく作る場合。

1. **lib に書く** — 1行目に説明の docstring を書く（スニペットの説明文になる）。トップレベルで `input()` を呼ばない。

   ```python
   """フェニック木（BIT）"""

   class Fenwick:
       ...
   ```

2. **テストを書く** — `tests/test_fenwick.py`。愚直解（素朴な for ループ）と、ランダムな入力で結果を比べる。

   ```python
   import random
   from fenwick import Fenwick      # pytest.ini の設定で lib/ から import できる

   def test_random_vs_naive():
       rng = random.Random(0)
       ...
   ```

3. **テストを実行する**

   ```sh
   .venv/bin/python -m pytest                       # 全部
   .venv/bin/python -m pytest tests/test_fenwick.py # 1ファイルだけ
   .venv/bin/python -m pytest -k max_right          # 名前で絞る
   ```

4. **スニペットを作り直す**（lib を変えたら毎回）

   ```sh
   .venv/bin/python tools/make_snippets.py
   ```

5. **コミット**

   ```sh
   git add lib/fenwick.py tests/test_fenwick.py .vscode/kyopro.code-snippets
   git commit -m "lib: fenwick を追加"
   ```

### いま落ちているテスト（＝既知のバグ）

`.venv/bin/python -m pytest` で失敗するものが修正対象。直したら再実行して緑になることを確認する。

- `prime(2)` が False になる
- `sieve_of_eratosthenes` で素数の2乗（4, 9, 25…）が素数扱いになる
- `segment_sieve` が区間内の小さい素数を消す・`print` が残っている
- `cmb` で k > n や k < 0 のとき 0 にならない
- `SegTree.max_right` が未実装

---

## Claude に頼むとき

[CLAUDE.md](CLAUDE.md) にルールがある。要点:

- `lib/` のロジックは自分で書く。Claude はバグや改善点を**指摘するだけ**。
- `tests/`・`tools/`・設定ファイルは Claude に任せてよい。

頼み方の例:

- 「`lib/segtree.py` の max_right を実装したのでテストして」
- 「`algo/312-...py` が TLE する。原因を指摘して（直さないで）」
- 「lib/fenwick.py のテストを書いて」

---

## ライセンス

[CC0 1.0](LICENSE)（パブリックドメイン）。`lib/` のコードは表記なしで自由にコピー・改変・提出に使ってよい。
