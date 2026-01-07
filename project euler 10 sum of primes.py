from math import factorial

def isPrime(n):
    if n == 1 or n== 0:
        return False
    if n == 2:
        return True
    m = n-1
    wilson = int((factorial(m)%(m+1))/m)*(m-1)+2
    if wilson == 2:
        return False
    return True

while True:
    print(isPrime(int(input())))
