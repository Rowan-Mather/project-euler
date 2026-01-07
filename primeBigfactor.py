no = 600851475143
i = int(no/2)+1

def isPrime(number):
	if number<=1 or number%2==0:
		return 0
	check=3
	maxneeded=number
	while check<maxneeded+1:
		maxneeded=number/check
		if number%check==0:
			return 0
		check+=2
	return 1
'''
if isPrime(no):
        i = no
else:
'''
while True:
        if isPrime(i) == 1 and no%i==0:
                break
        i-= 1

print(i)

#600851475143

