""" MODULE """
with open("adv9_test.txt", "r", encoding="utf-8") as file:
    inputty = file.read().splitlines()

bored = []
for i in inputty:
    bored.append(list(i))

UNIV_BLOCK = {"#"}
UNIV_OPEN = {"."}
UP_BLOCK = {"#", "-", "L", "J"}
DW_CON = {"|", "L", "J"}
DW_BLOCK = {"#", "-", "F", "7"}
UP_CON = {"|", "F", "7"}
RI_BLOCK = {"#", "|", "F", "L"}
LE_CON = {"-", "F", "L"}
LE_BLOCK = {"#", "|", "J", "7"}
RI_CON = {"-", "J", "7"}

def probe_hee_hee(nodu_x, nodu_y):
    """" BAND NAME """
    if bored[nodu_x][nodu_y] != ".":
        raise ValueError("Passed non dot to funcy boi")

    up_x = nodu_x - 1
    down_x = nodu_x + 1
    left_y = nodu_y - 1
    right_y = nodu_y + 1
    up, down, left, right = "", "", "", ""
    res = "."

    # Out of bounds
    up = "#" if up_x < 0 else bored[up_x][nodu_y]
    down = "#" if down_x >= len(bored) else bored[down_x][nodu_y]
    left = "#" if left_y < 0 else bored[nodu_x][left_y]
    right = "#" if right_y >= len(bored) else bored[nodu_x][right_y]

    if ((up in UP_BLOCK and down in DW_BLOCK) or
        (left in LE_CON and right in RI_CON)):
        res = "-"
    elif ((left in LE_BLOCK and right in RI_BLOCK) or
        up in UP_CON and down in DW_CON):
        res = "|"
    elif ((up in UP_BLOCK and left in LE_BLOCK) or
        (right in RI_CON and down in DW_CON)):
        res = "F"
    elif ((up in UP_BLOCK and right in RI_BLOCK) or
          (left in LE_CON and down in DW_CON)):
        res = "7"
    elif ((right in RI_BLOCK and down in DW_BLOCK) or
          (up in UP_CON and left in LE_CON)):
        res = "J"
    elif ((down in DW_BLOCK and left in LE_BLOCK) or
          (up in UP_CON and right in RI_CON)):
        res = "L"
    bored[nodu_x][nodu_y] = res
    print("x-x-x-x-x")
    print(nodu_x, nodu_y)
    print([up, down, left, right])
    return res != "."

print("OG: ")
for i in bored:
    print(i)

switch = True
while switch:
    switch = False
    for x, _ in enumerate(bored):
        for y, _ in enumerate(bored[0]):
            if bored[x][y] == ".":
                op = probe_hee_hee(x, y)
                if op:
                    switch = True

print("UNC: ")
for i in bored:
    print(i)
