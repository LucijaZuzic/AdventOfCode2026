fl = open("./day3/day3_part1_google.txt", "r", encoding = "UTF-8")
ll = fl.readlines()
fl.close()
mapa = [[x == "#" for x in l] for l in ll]
sq = 0
for rix in range(len(mapa)):
    for cix in range(len(mapa[rix])):
        if not mapa[rix][cix]:
            continue
        dimh = len(mapa) - rix
        dimv = len(mapa[rix]) - cix
        for dim in range(1, min(dimh, dimv)):
            okpos = 1
            for dir in [[0, 1], [1, 0], [1, 1]]:
                rpos = rix + dir[0] * dim
                cpos = cix + dir[1] * dim
                if not mapa[rpos][cpos]:
                    okpos = 0
                    break
            sq += okpos
print(sq)