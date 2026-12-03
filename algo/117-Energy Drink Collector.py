from collections import defaultdict
import sys

N,M=map(int,input().split())

store_price = defaultdict(int)

for _ in range(N):
    A,B=map(int,input().split())
    store_price[A]+=B

store_price_sort=sorted(store_price.items())

bought=0
payment=0

for drink in store_price_sort:
    bought+=drink[1]
    payment+=drink[0]*drink[1]

    if bought>=M:
        payment-=(bought-M)*drink[0]
        print(payment)
        sys.exit()
