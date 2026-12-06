fl = open("./day6/day6_part1_google.txt", "r", encoding = "UTF-8")
ll = fl.readlines()
fl.close()
cons = dict()
for l in ll:
    l2 = l.strip()
    p, cl = int(l2.split("-")[0]), [int(x) for x in l2.split("-")[1].split(",")]
    if p not in cons:
        cons[p] = set()
    for c in cl:
        cons[p].add(c)
        if c not in cons:
            cons[c] = set()
        cons[c].add(p)
dst = dict()
dv = []
for vv in cons:
    pts = [vv]
    dst[vv] = dict()
    dst[vv][vv] = 0
    while len(pts):
        cpt = pts[0]
        pts = pts[1:]
        for nb in cons[cpt]:
            if nb not in dst[vv]:
                dst[vv][nb] = dst[vv][cpt] + 1
                pts.append(nb)
    dv.append((sum(dst[vv].values()), vv))
dv = sorted(dv)
print(dv[0][1])