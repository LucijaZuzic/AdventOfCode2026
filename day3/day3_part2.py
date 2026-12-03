fl = open("./day3/day3_part1_google.txt", "r", encoding = "UTF-8")
ll = fl.readlines()
fl.close()
mapa = [[x == "#" for x in l] for l in ll]
prs = dict()
for rix in range(len(mapa)):
    for cix in range(len(mapa[rix])):
        if mapa[rix][cix]:
            prs[(rix, cix)] = set()
sq = 0
for p1 in prs:
    for p2 in prs:
        if p1 < p2:
            dx = p2[0] - p1[0]
            dy = p2[1] - p1[1]
            prs[p1].add((dx, dy))
            prs[p2].add((-dx, -dy))
            if (-dy, dx) in prs[p1] and (dx - dy, dx + dy) in prs[p1]:
                sq += 1
print(sq)