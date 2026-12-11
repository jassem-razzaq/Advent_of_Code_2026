with open("adv4.txt", "r", encoding="utf-8") as file:
    codes = file.read().splitlines()

def discombobulate(s, idx, c):
    listy = list(s)
    listy[idx] = c
    return "".join(listy)

def equals_three(chunkz):
    if not chunkz:
        return False
    for chunk in chunkz:
        for i, char in enumerate(chunk):
            if chunkz[0][i] == "?":
                chunkz[0] = discombobulate(chunkz[0], i, char)
            if char not in (chunkz[0][i], "?"):
                return False
    return True

def get_ansussy(barcode):
    sizeu = 1
    while True:
        chunkz = []
        for i in range(0, len(barcode), sizeu):
            part = barcode[i:i + sizeu]
            chunkz.append(part)
        # print(chunkz)
        if equals_three(chunkz):
            break
        sizeu += 1

    res_list = list(chunkz[0])
    for i in range(len(res_list)):
        if res_list[i] == "?":
            res_list[i] = "o"
    res = "".join(res_list)
    print(res)
    return len(res)

result = 0
for barcode in codes:
    result += get_ansussy(barcode)

print("Part 1: ")
print(result)

beeg_code_list = []
for barcode in codes:
    for i in list(barcode):
        beeg_code_list.append(i)
beeg_code = "".join(beeg_code_list)

print(get_ansussy(beeg_code))
