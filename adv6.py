import re

with open("adv6_test.txt", "r", encoding="utf-8") as file:
    grid_data = file.read().split()

adjasussy = {}
tempy = []
for i in grid_data:
    tempy.append(re.split("-|,", i))
grid_data = tempy

for row in grid_data:
    node = row[0]
    if node not in adjasussy:
        adjasussy[node] = set()
    for node2 in row[1:]:
        adjasussy[node].add(node2)
        if node2 not in adjasussy:
            adjasussy[node2] = {node}
        else:
            adjasussy[node2].add(node)

def zoomu(adj_dict):
    cornedges = []
    ressy = {}
    for node_links in adj_dict.items():
        if len(node_links[1]) < 4:
            cornedges.append(node_links[0])
    for node_links in adj_dict.items():
        adj_dict[node_links[0]] -= set(cornedges)
    for node_links in adj_dict.items():
        if adj_dict[node_links[0]] != set():
            ressy[node_links[0]] = node_links[1]
    return ressy

def check_ans(adj_dict):
    maxy = 0
    for link in adj_dict.values():
        maxy = max(maxy, len(link))
    if maxy == 1:
        return next(iter(adj_dict.values()))

ans = ""
while not ans:
    adjasussy = zoomu(adjasussy)
    ans = check_ans(adjasussy)
print(ans)
