c_1=list(map(int,input().split()))
c_2=list(map(int,input().split()))
c_3=list(map(int,input().split()))

d12,d13=c_1[0]-c_2[0],c_1[0]-c_3[0]

c_2_new=[c_2[i]+d12 for i in range(3)]
c_3_new=[c_3[i]+d13 for i in range(3)]

print('Yes' if c_1==c_2_new==c_3_new else 'No')
