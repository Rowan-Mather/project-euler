#Project Euler 17 - Number Letter Counts
total = 0

units = ["","one","two","three","four","five","six","seven","eight","nine"]
teens = ["eleven","twelve","thirteen","fourteen","fifteen","sixteen","seventeen","eighteen","nineteen"]
tens = ["ten","","twenty","thirty","forty","fifty","sixty","seventy","eighty","ninety"]
hundreds = ["onehundred","twohundred","threehundred","fourhundred","fivehundred","sixhundred","sevenhundred","eighthundred","ninehundred"]

#units,teens,tens
for i in range(1,10):
    print(units[i])
    total += len(units[i])
    
print("ten")
total += 3

for i in range(0,9):
    print(teens[i])
    total += len(teens[i])

for j in range(2,10):
    for i in range(0,10):
        print(tens[j]+units[i])
        total += len(tens[j]+units[i])
        

#hundreds
for h in range(0,9):
    print(hundreds[h])
    total += len(hundreds[h])
    
    for i in range(1,10):
        print(hundreds[h] + "and" + units[i])
        total += len(hundreds[h] + "and" + units[i])

    print(hundreds[h] + "andten")
    total += len(hundreds[h] + "andten")

    for i in range(0,9):
        print(hundreds[h] + "and" + teens[i])
        total += len(hundreds[h] + "and" + teens[i])

    for j in range(2,10):
        for i in range(0,10):
            print(hundreds[h] + "and" + tens[j] + units[i])
            total += len(hundreds[h] + "and" + tens[j] + units[i])

#thousand
print("onethousand")
total += len("onethousand")

print("Le Grand Totale is.....", str(total) + "!!!")
    

