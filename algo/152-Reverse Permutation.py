N=int(input())
S=input()

parity=1
print_list=[0 for _ in range(N)]

first,last=0,N-1

for i in range(N-1,-1,-1):
    if S[i]=='o':
        parity+=1
        if parity%2==0:
            print_list[first]=i+1
            first+=1

        elif parity%2==1:
            print_list[last]=i+1
            last-=1

    if S[i]=='x':
        if parity%2==0:
            print_list[first]=i+1
            first+=1

        elif parity%2==1:
            print_list[last]=i+1
            last-=1

print(*print_list)
            
            
        

