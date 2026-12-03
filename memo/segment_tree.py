class SegTree:
    def __init__(self, op, e, v):
        # v: 初期配列（長さ n）
        # 1. op, e, n を保存
        self.op=op
        self.e=e
        self.n=len(v)
        # 2. size = n 以上の最小の 2 のべき
        self.size=1
        while self.size<self.n:
            self.size=self.size*2
        # 3. d = 長さ 2*size のリスト（すべて e）
        self.d=[e]*(2*self.size)
        # 4. 葉 d[size + i] に v[i] を入れる
        for i in range(self.n):
            self.d[self.size+i]=v[i]
        # 5. k = size-1 から 1 まで、d[k] = op(d[2k], d[2k+1])
        for k in range(self.size-1,0,-1):
            self.d[k]=op(self.d[2*k], self.d[2*k+1])

    def set(self, p, x):
        # A[p] = x（0-indexed）。葉を書き換え、根まで親を再計算
        p+=self.size
        self.d[p]=x
        while p!=1:
            p=p//2
            self.d[p]=self.op(self.d[2*p], self.d[2*p+1])

    def get(self, p):
        # A[p] を返す
        return self.d[self.size+p]

    def prod(self, l, r):
        # op(A[l], ..., A[r-1]) を返す（半開区間。l == r なら e）

        l+=self.size
        r+=self.size
        sml=self.e
        smr=self.e
        
        while l<r:
            if l%2==1:
                sml=self.op(sml,self.d[l])
                l+=1
            if r%2==1:
                smr=self.op(self.d[r-1],smr)
                r-=1
            l=l//2
            r=r//2

        return self.op(sml,smr)

    def all_prod(self):
        # 配列全体の op（= 根の値）
        return self.d[1]

    def max_right(self, l, f):
        # f(op(A[l], ..., A[r-1])) が True である最大の r を返す
        # 前提: f(e) は True、一度 False になったら以降も False
        if l == self.n:
            return self.n
        l += self.size
        sm = self.e          # ここまで取り込んだ部分の op
        while True:
            # (1) l が左の子（偶数）の間、親へ上がる
            while l%2==0:
                l=l//2
            # (2) op(sm, d[l]) で f が False なら → 下りに入る:
            if f(self.op(sm,self.d[l]))==False:
            #       l が葉（l >= size）になるまで:
                while l<self.size:
            #         l を左の子へ。左の子を取り込んでも True なら、取り込んで l を右の子へ
                    l=l*2
                    if f(self.op(sm,self.d[l])):
                        l+=1
            #       葉に着いたら l - size を返す
            # (3) True なら取り込んで、l を 1 つ右へ
            #     l が 2 のべきになったら n を返す
N,Q=map(int,input().split())
a=list(map(int,input().split()))

st=SegTree(lambda a, b: a + b, 0, [5, 3, 7, 9, 6, 4, 1, 2])

