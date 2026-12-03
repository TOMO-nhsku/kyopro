#入力
import sys
input = sys.stdin.readline

A=list(map(int,input().split()))

#出力
print('\n'.join(' '.join(map(str, l)) for l in L)) #2次元配列Lの要素を改行、空白区切りで高速出力

#Counter
from collections import Counter
a = ['a', 'b', 'c', 'd', 'a', 'a', 'b']
c = Counter(a)  # c:{'a': 3, 'b': 2, 'c': 1, 'd': 1}

print(c.keys())  #['a', 'b', 'c', 'd']

print(c.values())  #[3, 2, 1, 1]

print(c.items())  # [('a', 3), ('b', 2), ('c', 1), ('d', 1)]

#defaultdict
from collections import defaultdict

d = defaultdict(int)
d["a"] += 1
print(d["a"])  # 0 + 1 = 1

#bisect
import bisect              
bisect.bisect_left(a, x)   # aのリストに対して値xを二分探索して、左側の挿入点を返す
bisect.bisect_right(a, x)  # aのリストに対して値xを二分探索して、右側の挿入点を返す
bisect.bisect(a, x)        # bisect_right(a, x)と同様
bisect.insort_left(a, x)   # ソートされた順序に保ちつつ挿入する
bisect.insort_right(a, x)  # ソートされた順序に保ちつつ挿入する、insort_leftと似ている
bisect.insort(a, x)        # ソートされた順序に保ちつつ挿入する、insort_leftと似ている

#heapq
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

'''
提出前チェックリスト（tomoの失敗パターン対応）

TLE対策

import sys; input = sys.stdin.readline を常にテンプレに入れる
計算量を見積もる。10^8を超えたら通らないと判断する
in 判定は list ではなく set / dict
文字列連結は ''.join()
それでも重ければ PyPy または Codon で再提出（CPythonのままにしない）

RE対策

0-indexed / 1-indexed の混在を確認
配列外参照（N-1, N+1 の境界）
再帰は sys.setrecursionlimit(10**7)、深いならBFS/明示スタックに置き換える

WA対策

サンプルを全部通す（1つだけ通して出さない）
N=1、最大値、全部同じ値、の3つを手で確認してから提出
'''
#bit全探索:Yes/Noを2進数で表現。論理和で1を確認していく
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

#尺取り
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

#素数判定
def prime(number):
    if number%2==0:
        return False
    if number==1:
        return False
    div=3
    while div*div<=number:
        if number%div==0:
            return False
        div+=2
    return True

#素数列挙
import math

def sieve_of_eratosthenes(n):
    prime = [True for i in range(n+1)]
    prime[0] = False
    prime[1] = False

    sqrt_n = math.ceil(math.sqrt(n))
    for i in range(2, sqrt_n):
        if prime[i]:
            for j in range(2*i, n+1, i):
                prime[j] = False

    return prime

def segment_sieve(a, b):
    sqrt_b = math.ceil(math.sqrt(b))
    prime_small = [True for i in range(sqrt_b)]
    prime = [True for i in range(b-a+1)]

    for i in range(2, sqrt_b):
        if prime_small[i]:
            for j in range(2*i, sqrt_b, i):
                prime_small[j] = False
            for j in range((a+i-1)//i*i, b+1, i):
                print('j: ', j)
                prime[j-a] = False

    return prime

#BFS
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

#Union-Find
class UnionFind:
    def __init__(self, n):
        # parents配列: 
        # 自分が根（代表元）の場合は、そのグループの「サイズのマイナス値」を入れる。
        # 初期状態は全員がサイズ1の独立したグループなので、すべて -1。
        # 自分が子要素の場合は、親のインデックスが入る。
        self.parents = [-1] * n

    def find(self, x):
        """要素xが属するグループの根（代表元）を返す"""
        if self.parents[x] < 0:
            return x  # 自分が根なら自分の番号を返す
        else:
            # 【経路圧縮】親を辿りながら、全員を直接「一番上の根」に繋ぎ直す
            self.parents[x] = self.find(self.parents[x])
            return self.parents[x]

    def union(self, x, y):
        """要素xと要素yのグループを併合する"""
        x = self.find(x) # xの根を探す
        y = self.find(y) # yの根を探す
        
        if x == y:
            return # すでに同じグループなら何もしない
        
        # サイズが大きい方のグループに、小さい方のグループを吸収させる（Union by Size）
        if self.parents[x] > self.parents[y]:
            x, y = y, x # xの方がサイズが大きくなるように入れ替える
            
        self.parents[x] += self.parents[y] # xのサイズにyのサイズを足し込む
        self.parents[y] = x # yの親をxに書き換える

    def size(self, x):
        """要素xが属するグループのサイズ（人数）を返す"""
        return -self.parents[self.find(x)]

#再起全探索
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

#ダイクストラ法
import heapq
import sys
input = sys.stdin.readline

def dijkstra(start, N, graph):
    """
    ダイクストラ法を用いて、始点から各頂点への最短距離を求める
    :param start: 始点のノード番号 (0-indexed)
    :param N: 頂点の総数
    :param graph: graph[u] = [(cost, v), ...] の形式の隣接リスト
    :return: 始点から各頂点への最短距離のリスト
    """
    # 距離配列を無限大で初期化
    dist = [float('inf')] * N
    dist[start] = 0
    
    # キューには (現在の最短距離, 現在のノード) を入れる
    queue = [(0, start)]
    
    while queue:
        current_cost, current_node = heapq.heappop(queue)
        
        # 【重要】取り出した距離が、すでに記録されている最短距離より大きい場合はスキップ
        # これがないと計算量が爆発しTLEになります
        if current_cost > dist[current_node]:
            continue
            
        # 現在のノードから繋がるすべての隣接ノードを探索
        for cost, next_node in graph[current_node]:
            new_cost = current_cost + cost
            
            # より短い経路が見つかった場合のみ更新し、キューに追加する
            if new_cost < dist[next_node]:
                dist[next_node] = new_cost
                heapq.heappush(queue, (new_cost, next_node))
                
    return dist

N = int(input())
graph = [[] for _ in range(N)]

for i in range(N - 1):
    A, B, X = map(int, input().split())
    #graph[現在地].append((コスト, 行き先)) の形で辺を張る
    graph[i].append((A, i + 1))
    graph[i].append((B, X - 1))

dist = dijkstra(0, N, graph)
print(dist[N - 1])

#大きい数（10**6程度）の組み合わせ高速化
def make_tables(mod, n):
    """
    階乗テーブル、逆元の階乗テーブルを作成する
    """
    fac = [1, 1] # 階乗テーブル・・・(1)
    ifac = [1, 1] #逆元の階乗テーブル・・・(2)
    inverse = [0, 1] #逆元テーブル・・・(3)
    
    for i in range(2, n+1):
        fac.append((fac[-1] * i) % mod)
        inverse.append((-inverse[mod % i] * (mod//i)) % mod)
        ifac.append((ifac[-1] * inverse[-1]) % mod)
    return fac, ifac

def cmb(n, k, mod, fac, ifac):
    """
    nCkを計算する
    """
    k = min(k, n-k)
    return fac[n] * ifac[k] * ifac[n-k] % mod
