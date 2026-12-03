n,a,b=map(int,input().split())
mod=10**9+7

k=a
"""
階乗テーブル、逆元の階乗テーブルを作成する
"""
fac = [1, n-k+1] # 階乗テーブル・・・(1)
ifac = [1, 1] #逆元の階乗テーブル・・・(2)
inverse = [0, 1] #逆元テーブル・・・(3)
    
for i in range(2, k+1):
    fac.append((fac[-1] * (n-k+i)) % mod)
    inverse.append((-inverse[mod % i] * (mod//i)) % mod)
    ifac.append((ifac[-1] * inverse[-1]) % mod)

"""
nCkを計算する
"""
nCa = fac[a] * ifac[a] % mod


k=b
"""
階乗テーブル、逆元の階乗テーブルを作成する
"""
fac = [1, n-k+1] # 階乗テーブル・・・(1)
ifac = [1, 1] #逆元の階乗テーブル・・・(2)
inverse = [0, 1] #逆元テーブル・・・(3)
    
for i in range(2, k+1):
    fac.append((fac[-1] * (n-k+i)) % mod)
    inverse.append((-inverse[mod % i] * (mod//i)) % mod)
    ifac.append((ifac[-1] * inverse[-1]) % mod)
nCb = fac[b] * ifac[b] % mod

print((pow(2,n,mod)-nCa-nCb-1)%mod)


