'''
S=input()
N=len(S)

#良い文字列かの判定
def prepal(s,n):
    dif=0
    for i in range((n+1)//2):
        if s[i]!=s[-i-1]:
            dif+=1
        if dif>1:
            return 0
            break
    if dif<=1:
        return 1

count=0
#部分文字列の列挙
for i in range(N):
    for j in range(N-i):
        count+=prepal(S[i:i+j+1],j+1)
        
print(count)
'''
#考えていること
##部分文字列を愚直に列挙するとそれだけでO(|S|^2),良い文字列かの判断は愚直にやるとO(|S|)。これが現状のコード
##最終的にO(|S|^2)程度にしたいので部分文字列の列挙の仕方を考える
##n文字目から始まる部分文字列のうち良い文字列が何個あるかをO(|S|)で考えたい。
###n文字目と同じ文字が出た時だけ良いか確認？→最後の文字だけ違う場合を弾けない
###n文字目から最後までの文字列を前半分と真ん中(奇数文字数の時のみ)、後半分に分ける。カウントを簡略化できるか。
####後ろから文字を消していくことをリスト間の移動で表現→結局良い文字列の判定を簡略化できない。

S=input()
N=len(S)
count=0
#奇数文字数
for i in range(N):
    dif=0
    for j in range(min(i+1,N-i)):
        if S[i-j]!=S[i+j]:
            dif+=1
            if dif>1:
                break
        count+=1

#偶数文字数
for i in range(N-1):
    dif=0
    for j in range(min(i+1,N-i-1)):
        if S[i-j]!=S[i+j+1]:
            dif+=1
            if dif>1:
                break
        count+=1
print(count)


    
