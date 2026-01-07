def isPrime(number):
    if number == 1:
        return False
    if number == 2:
        return True
    if number%2==0:
        return False
    sqrtn = int(number**1/2)
    for i in range(2,sqrtn+1):
        if number%i==0:
            return False
    return True

no = 1
n = 0
while n < 10001:
    if isPrime(no)==True:
        n+=1
    no +=1
    
print(no-1)
