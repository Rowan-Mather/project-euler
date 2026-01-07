alphabet = {'A':1,'B':2,'C':3,'D':4,'E':5,'F':6,'G':7,'H':8,'I':9,'J':10,'K':11,'L':12,'M':13,'N':14,'O':15,'P':16,'Q':17,'R':18,'S':19,'T':20,'U':21,'V':22,'W':23,'X':24,'Y':25,'Z':26}

names = open("C:/Users/rowan/Documents/Rowan/Coding/Python/Project Euler/euler22_5000names.txt","r")
x = names.read()
names.close()
x = x.replace('"',"")
x = x.split(',')
x.sort()

grandtotal = 0
for i in range(len(x)):
    t = 0
    for j in range(len(x[i])):
        t = t + alphabet[x[i][j]]
    grandtotal = grandtotal + t*i
    if i % 100 == 0: print(i)

print(grandtotal)
    
