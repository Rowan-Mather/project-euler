sumi = 0
sums = 0

for i in range(1,101):
    sumi = sumi + i

sumi = sumi**2

for j in range(1,101):
    sums = sums + j**2

print(sumi - sums)
