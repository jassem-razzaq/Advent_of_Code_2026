import math

with open("adv5.txt", "r", encoding="utf-8") as file:
    buttons = file.read().split()

print(buttons)

def multy(aa: int, mult: int):
    return aa*mult

def backspace(aa: int):
    if aa == 0:
        return 0
    aa = str(a)[:-1]
    if not aa:
        return 0
    return int(aa)

def kawarimi_no_jutsu(aa: int, body: int, kawarimi: int):
    res = ""
    for _, char in enumerate(list(str(aa))):
        if char == str(body):
            res += str(kawarimi)
        else:
            res += char
    return int(res)

def insert_num(aa: int, num: int):
    if aa == 0:
        return num
    return int(str(aa) + str(num))

def divvy(aa: int, div: int):
    return math.floor(aa/div)

def octy(aa: int):
    return int(format(aa, "o"))

def press_botan_test(aa, botan):
    # tempy = aa
    if botan == buttons[0]:
        aa = insert_num(aa, int(botan[1]))
    elif botan == buttons[1]:
        aa = multy(aa, int(botan[2]))
    elif botan == buttons[2]:
        aa = divvy(aa, int(botan[2]))
    elif botan == buttons[3]:
        aa = kawarimi_no_jutsu(aa, int(botan[1]), int(botan[4]))
    elif botan == buttons[4]:
        aa = octy(aa)
    elif botan == buttons[5]:
        aa = backspace(aa)
    # print(tempy, botan, aa)
    return aa

def press_botan(aa, botan):
    # tempy = aa
    if botan in buttons[0:2]:
        aa = insert_num(aa, int(botan[1]))
    elif botan in buttons[2:4]:
        aa = multy(aa, int(botan[2]))
    elif botan == buttons[4]:
        aa = divvy(aa, int(botan[2]))
    elif botan in buttons[5:7]:
        aa = kawarimi_no_jutsu(aa, int(botan[1]), int(botan[4]))
    elif botan == buttons[7]:
        aa = octy(aa)
    elif botan == buttons[8]:
        aa = backspace(aa)
    # print(tempy, botan, aa)
    return aa

def press_botanz(aa, botanzy, numbyys):
    for botan in botanzy:
        aa = press_botan(aa, botan)
        numbyys.add(aa)
        if aa == 0:
            break
        # print(botanzy, aa, botan, addy)
    return aa

numbys = {0}
a = 0
botan_combi = []
for botan1 in buttons:
    for botan2 in buttons:
        for botan3 in buttons:
            botan_combi.append([botan1, botan2, botan3])

for botanz in botan_combi:
    # print(botanz)
    a = press_botanz(a, botanz, numbys)
    a = 0
print(sum(numbys))
