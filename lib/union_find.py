"""Union-Find（経路圧縮 + Union by Size）"""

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
