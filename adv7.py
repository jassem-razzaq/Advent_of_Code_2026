""" MODULE """
import re
from collections import defaultdict


with open("adv7.txt", "r", encoding="utf-8") as file:
    data = file.read().splitlines()

def betweeeeen(pt_a, pt_b):
    """ FUNCTION """
    return [int((int(pt_a[0]) + int(pt_b[0]))/2), int((int(pt_a[1]) + int(pt_b[1]))/2)]

def translate(data_):
    """ FUNCTION """
    ressy_ = {}
    for d in data_:
        splitty = re.split(" |,", d)
        point = splitty[0]
        if splitty[2] == "at":
            ressy_[point] = ["point", splitty[3], splitty[4]]
        elif splitty[2] == "between":
            ressy_[point] = ["between", splitty[3], splitty[5]]
        else:
            ressy_[point] = ["connect", splitty[5], splitty[2], splitty[3]]
    return ressy_

def kage_bunshin_no_jutsu(point):
    """ FUNCTION """
    for res in duplicates[tuple(dicty[point])]:
        if res != point:
            return res
    return "Error"

def pointy_helpy(point):
    """ FUNCTION """
    command = dicty[point]
    res = find_pointy(command)
    if res is None:
        res = find_pointy(dicty[kage_bunshin_no_jutsu(point)])
    return res

def find_pointy(command):
    """ FUNCTION """
    print(command)
    typeu = command[0]
    if typeu == "point":
        return [command[1], command[2]]
    if typeu == "connect":
        valyoo = dicty.get(command[1])
        if not valyoo:
            return None
        base = find_pointy(valyoo)
        return  [int(base[0]) + int(command[2]), int(base[1]) + int(command[3])]
    if typeu == "between":
        valyoo1 = dicty.get(command[1])
        if not valyoo1:
            return None
        valyoo2 = dicty.get(command[2])
        if not valyoo2:
            return None
        base1 = find_pointy(dicty[command[1]])
        base2 = find_pointy(dicty[command[2]])
        return betweeeeen(base1, base2)

dicty = translate(data)
grouped = defaultdict(list)

for key, value in dicty.items():
    grouped[tuple(value)].append(key)

duplicates = {
    value: keys
    for value, keys in grouped.items()
    if len(keys) > 1
}

# print(dicty)
print(duplicates)

instruction = dicty["SHOVEL"]
print(find_pointy(instruction))
# print(pointy_helpy("X"))
