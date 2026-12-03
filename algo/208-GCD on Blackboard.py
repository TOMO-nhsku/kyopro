N=int(input())
A=list(map(int,input().split()))


def divnum(num):
    divisor=set()
    i=1
    while i*i<=num:
        if num%i==0:
            divisor.add(i)
            divisor.add(num//i)
        i+=1
    return divisor

if N==2:
    print(max(A))

else:
    GCD=(divnum(A[0])&divnum(A[1]))|(divnum(A[1])&divnum(A[2]))|(divnum(A[2])&divnum(A[0]))
    GCDtrue=set()
    for gcd in GCD:
        state=0
        for a in A:
            if a%gcd!=0:
                state+=1
                if state==2:
                    break
        if state!=2:
            GCDtrue.add(gcd)

    print(max(GCDtrue))
            
            
