N=int(input())
A=list(map(int,input().split()))

A_sum=sum(A)
line=A_sum//2
count=0
i=0

while count<line:
  count+=A[i]
  i+=1
pattern1=2*count - A_sum
pattern2=2*A[i-1]-pattern1
print(min(pattern1,pattern2))
