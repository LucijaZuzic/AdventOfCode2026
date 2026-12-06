fl = open("./day6/day6_part1_google.txt", "r", encoding = "UTF-8")
ll = fl.readlines()
fl.close()
xy = dict()
xy[1] = [47, 30]
xy[2] = [29, 59]
xy[3] = [56, 35]
fid = 2026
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
for vv in xy:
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
for vv in cons:
    ci = set()
    for i in xy:
        dtotal = dst[i][vv]
        cn = set()
        for xd in range(0, dtotal + 1):
            yd = dtotal - xd
            cn.add((xy[i][0] + xd, xy[i][1] + yd))
            cn.add((xy[i][0] + xd, xy[i][1] - yd))
            cn.add((xy[i][0] - xd, xy[i][1] - yd))
            cn.add((xy[i][0] - xd, xy[i][1] + yd))
        if len(ci):
            ci = ci.intersection(cn)
        else:
            ci = cn
    if len(ci) == 1:
        xy[vv] = [list(ci)[0][0], list(ci)[0][1]]
        if vv not in dst:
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
        ci2 = set()
        for i in xy:
            dtotal = dst[i][fid]
            cn = set()
            for xd in range(0, dtotal + 1):
                yd = dtotal - xd
                cn.add((xy[i][0] + xd, xy[i][1] + yd))
                cn.add((xy[i][0] + xd, xy[i][1] - yd))
                cn.add((xy[i][0] - xd, xy[i][1] - yd))
                cn.add((xy[i][0] - xd, xy[i][1] + yd))
            if len(ci2):
                ci2 = ci2.intersection(cn)
            else:
                ci2 = cn
        if len(ci2) == 1:
            print(str(list(ci2)[0][0]) + "," + str(list(ci2)[0][1]))
            break