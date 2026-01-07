def fact(no):
    if no == 1:
        return 0
    facts = [1]
    for i in range(2,int(no/2)+1):
        if no % i == 0: facts.append(i)
    return sum(facts)

amicables = []
for nos in range(1,10000):
    a = nos
    b = fact(a)
    if fact(b) == a and a != b: amicables.append(nos)

print(amicables, sum(amicables)-1)

                
