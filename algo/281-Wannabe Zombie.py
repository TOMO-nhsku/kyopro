N=int(input())
A=list(map(int,input().split()))

s,g=A[0],A[N-1]

if N!=1:
    print((g-s)//2)

    for i in range(1,N-1):
        enc_1=(A[i-1]+A[i])//2
        enc_2=(A[i]+A[i+1])//2

        t_enc_1=abs(enc_1-A[i])
        t_enc_2=abs(enc_2-A[i])

        t_1=t_enc_1+max((A[i-1]-s)//2,(g-A[i])//2)
        t_2=t_enc_2+max((A[i]-s)//2,(g-A[i+1])//2)

        print(min(t_1,t_2))

    print((g-s)//2)
else:
    print(0)
