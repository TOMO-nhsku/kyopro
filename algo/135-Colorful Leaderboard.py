N=int(input())
a=list(map(int,input().split()))

color=set()
free_color=0

for rate in a:
    if 1<=rate<=399:
        color.add('gray')
        
    if 400<=rate<=799:
        color.add('brown')
        
    if 800<=rate<=1199:
        color.add('green')
        
    if 1200<=rate<=1599:
        color.add('lightblue')
        
    if 1600<=rate<=1999:
        color.add('blue')
        
    if 2000<=rate<=2399:
        color.add('yellow')

    if 2400<=rate<=2799:
        color.add('orange')

    if 2800<=rate<=3199:
        color.add('red')

    if 3200<=rate:
        free_color+=1

print(max(len(color),1),len(color)+free_color)
