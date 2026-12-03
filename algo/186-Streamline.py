N,M=map(int,input().split())
X=list(map(int,input().split()))

X.sort()
X_dis=[]

for i in range(M-1):
    X_dis.append(X[i+1]-X[i])


X_dis.sort()
print(sum(X_dis[:M-N]) if M>=N else 0)
