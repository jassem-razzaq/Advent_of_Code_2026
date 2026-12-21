with open("adv8.txt", "r", encoding="utf-8") as file:
    raw_data = file.read().splitlines()

seed = raw_data[0].split()[1]
start = int(raw_data[1].split()[2])
length = int(raw_data[2].split()[2])
print(seed, start, length)

def beegify(seedy, n=1):
    """ FUNCTION """
    chunk = []
    splitty = list(seedy)
    for j in range(n-1, len(seedy)):
        if len(chunk) < n:
            chunk.append(splitty[j])
        else:
            break
    chunk.reverse()
    ressy = list(seedy) + chunk
    return "".join(ressy)

print(beegify(seed))

ctr = 1
while len(seed) < (start+length):
    seed = beegify(seed, ctr)
    ctr += 1
    print(seed)
print(len(seed))
print(seed[start-1:start+length-1])
