"""素数判定（試し割り）"""

def prime(number):
    if number%2==0:
        return False
    if number==1:
        return False
    if number==2:
        return True
    div=3
    while div*div<=number:
        if number%div==0:
            return False
        div+=2
    return True
