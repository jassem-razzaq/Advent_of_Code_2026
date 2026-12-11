# Part 1
with open("adv1.txt", "r", encoding="utf-8") as file:
    ids = file.read().splitlines()

dicty = {}
for i in ids:
    if i not in dicty:
        dicty[i] = 1
    else:
        dicty[i] += 1

listy = []
for i in range(3):
    maxy = 0
    ressy = 0
    for idee, count in dicty.items():
        if idee not in listy and count > maxy:
            ressy, maxy = idee, count
    listy.append(ressy)

final = 1
for i in listy:
    final *= int(i)
print("Part 1: ")
print(listy)
print(final)

# Part 2
listy = []
for i in range(3):
    minny = float('inf')
    ressy = 0
    for idee, count in dicty.items():
        if idee not in listy and count < minny:
            ressy, minny = idee, count
    listy.append(ressy)

final = 1
for i in listy:
    final *= int(i)
print("Part 2:")
print(listy)
print(final)
