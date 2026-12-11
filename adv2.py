inputty = "gogggvgoygogooooygggvyvrovogrovgyooyyrgggovogvogroryvorrgorrovvogvgogvroygoygvvovvgvroygoyrgvovvgoovyyrrroyvovvogrgvoorgggoovoyvvoogggrvroogyryygyyrogroorgogrgvyrvooyvvoggvgoygroogrovrgygggoygovgvvyrvvvovovorgggooorgvvgrrgyvgyoyogvgoyyovgoyrvvogvyvovoovoogrvggoggoooyoorgorrgrrvyrvyyggorggoogyrgyoovrgrgogorgyoovvrrovooorrovvorrryrvvorryrvgggvogrorrvoroggovvggoovovgoygvgrvgooorvvooooyyoogvroyrgorggrggogyygogggggyrogygrvgrooovoooorvoyrovvgygororvvvvrovroygyogryoogyyogogvygyororrgvgrggorgggvvvogrygrroyvoorovrovvgorgvygrvvovoyvovggyovoygggovrooygggovggogvrgvgrooogooooyoovrrgggggoogvyorvorvgggggyroryogrrgryoyvrgvgorgogoogovyvvyggvgrgroyrvgggogovvvovgrvvgooogggyvrggyrovvggrvvgggrrrvgvgoorvgogvryrvorvrvgoyoogoovgvgyygggyvgvyggoogrvoogovoyryvvvvgvrogovyovorrorgggyvvvvvgyvgvrgyvggvyggrogogrogoyrogoogoyoyovygoggvrgogovoggyyrgogggrggvoorvyooogyorooggrvyyogryggogrovvgvyvgyooovggrgyrrgovvgyroovyovggvyygggrgvrrggvvyggvvoovvvrovyvvgvovogrgvgvogoyrvovvogovgyvroorvgyovoyvgoooorgogrooyg"

path = list(inputty)

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

r, o, y, g, b, v = Node('r'), Node('o'), Node('y'), Node('g'), Node('b'), Node('v')
r.next, o.next, y.next, g.next, b.next, v.next = o, y, g, b, v, r

def nissan_pathfinder(starto, path):
    count = 0
    for step in path:
        while starto.next.data != step:
            count += 1
            starto = starto.next
        count += 1
        starto = starto.next
    return count

print("Part 1: ")
print(nissan_pathfinder(r, path))

# Part 2 (could have done this way easier, d'oh!)
# r o y g b v
dicty = {}
for i in path:
    if i not in dicty:
        dicty[i] = 1
    else:
        dicty[i] += 1
res = []
starto = r

for maxy in range(6, 0, -1):
    check = starto
    cur = maxy
    while cur != 0:
        check = check.next
        cur -= 1
    while check.data in dicty and dicty[check.data] != 0:
        res.append(check.data)
        dicty[check.data] -= 1

print("Part 2:")
print(nissan_pathfinder(r, res))
