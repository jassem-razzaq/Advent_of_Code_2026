with open("adv3.txt", "r", encoding="utf-8") as file:
    inputty = file.read().splitlines()

forest = []
for i in inputty:
    forest.append(list(i))

s = len(forest)
count = 0

for x in range(s):
    for y in range(s):
        if forest[x][y] == "#":
            beeg = s - max(x,y)
            # print(x, y, beeg)
            for i in range(1, beeg):
                cur = forest[x][y]
                right = forest[x][y+i]
                bot = forest[x+i][y]
                diag = forest[x+i][y+i]
                # print("i:", i)
                # print(cur, right)
                # print(bot, diag)
                if cur == right == bot == diag == "#":
                    count += 1
print("Part 1: ")
print("count:",count)

# Part 2
s = len(forest)
count = 0

for x in range(s):
    for y in range(s):
        beeg = s - max(x,y)
        # print(x, y, beeg)
        for i in range(1, beeg):
            # print("i:", i)
            cur = forest[x][y]
            right = forest[x][y+i]
            bot = forest[x+i][y]
            diag = forest[x+i][y+i]
            if cur == right == bot == diag == "#":
                count += 1
            for j in range(1, i):
                cur2 = forest[x][y+j]
                right2 = forest[x+j][y+i]
                bot2 = forest[x-j+i][y]
                diag2 = forest[x+i][y-j+i]
                # print("j:", j)
                # print(cur2, right2)
                # print(bot2, diag2)
                if cur2 == right2 == bot2 == diag2 == "#":
                    count += 1
print ("Part 2:")
print (count)
