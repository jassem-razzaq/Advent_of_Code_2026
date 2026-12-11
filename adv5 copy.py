import math

with open("adv5.txt", "r", encoding="utf-8") as file:
    buttons = file.read().split()

print(buttons)

def multy(a: int, mult: int):
    return a*mult

def backspace(a: int):
    if a == 0:
        return 0
    a = str(a)[:-1]
    if not a:
        return 0
    return int(a)

def kawarimi_no_jutsu(a: int, body: int, kawarimi: int):
    res = ""
    for _, char in enumerate(list(str(a))):
        if char == str(body):
            res += str(kawarimi)
        else:
            res += char
    return int(res)

def insert_num(a: int, num: int):
    if a == 0:
        return num
    return int(str(a) + str(num))

def divvy(a: int, div: int):
    return math.floor(a/div)

def octy(a: int):
    return int(format(a, "o"))

