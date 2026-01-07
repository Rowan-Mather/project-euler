for a in range(1000):
    for b in range(1000):
        for c in range(1000):
            if a+b+c == 1000:
                if a<b and b<c:
                    if a**2 + b**2 == c**2:
                        print("super yay", a, b, c, a*b*c)
                        input()
    
#prints: super yay 200 375 425 31875000
