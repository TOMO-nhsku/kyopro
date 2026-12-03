def calc_even_cost(a,b,x,y):
    return min(a,b)*min(abs(x),abs(y))*2 + (abs(abs(x)-abs(y))//2)*min(A+B,4*min(A,B))
    
T=int(input())

for _ in range(T):
    A,B,X,Y=map(int,input().split())

    if (X+Y)%2==0:
        print(calc_even_cost(A,B,X,Y))

    else:
        print(min(calc_even_cost(A,B,X+1,Y)+A,calc_even_cost(A,B,X-1,Y)+A,calc_even_cost(A,B,X,Y+1)+B,calc_even_cost(A,B,X,Y-1)+B))




