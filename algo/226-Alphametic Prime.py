import sys
import math

S=list(input())

def sieve_of_eratosthenes(n):
    prime = [True for i in range(n+1)]
    prime[0] = False
    prime[1] = False

    sqrt_n = math.ceil(math.sqrt(n))
    for i in range(2, sqrt_n):
        if prime[i]:
            for j in range(2*i, n+1, i):
                prime[j] = False

    return prime

def ST(number_list):
    for i in range(len(S)-1):
        for j in range(i+1,len(S)):
            if (S[i]==S[j])!=(number_list[i]==number_list[j]):
                return False
    return True

STprimes=sieve_of_eratosthenes(10**(len(S))-1)

for i in range(max(3,10**(len(S)-1)+1),10**(len(S))+1,2):
    if STprimes[i] and ST(list(str(i))):
        print(i)
        sys.exit()

print(-1)
