import sys
import math
MOD=10**9+7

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

X,Y=map(int,input().split())

move=(X+Y)//3
dis=abs(X-Y)
a=(move-dis)//2
fac,ifac = make_tables(MOD,move)

if ((X+Y)%3 != 0) or a<0 or a>move:
    print(0)
    sys.exit()

print(cmb(move,a,MOD,fac,ifac))

