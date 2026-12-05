fl = open("./day5/day5_part1_google.txt", "r", encoding = "UTF-8")
ll = fl.readlines()
fl.close()
i1 = 0
s1 = "0"
btsa = ll[0].strip()[1:-1].split("] [")

so2 = set()
def addn(intvo, strvo, bts, ste, mnum):
    if (intvo, len(ste), mnum) in so2:
        return [[intvo, strvo, ste]]
    if len(ste) >= mnum:
        return [[intvo, strvo, ste]]
    so2.add((intvo, len(ste), mnum))
    retv = []
    for c in bts:
        if c[0] == "/":
            intv = intvo / int(c[1:])
            intv = int(str(intv).split(".")[0])
            strv = str(intv)
            if intv > 9999:
                continue
            s2 = [s for s in ste]
            s2.append(c)
            r2 = addn(intv, strv, bts, s2, mnum)
            for rr in r2:
                retv.append(rr)
            continue
        if c[0] == "*":
            intv = intvo * int(c[1:])
            strv = str(intv)
            if intv > 9999:
                continue
            s2 = [s for s in ste]
            s2.append(c)
            r2 = addn(intv, strv, bts, s2, mnum)
            for rr in r2:
                retv.append(rr)
            continue
        if "->" in c:
            a1, a2 = [int(a) for a in c.split("->")]
            strv = strvo.replace(str(a1), str(a2))
            intv = int(strv)
            if intv > 9999:
                continue
            s2 = [s for s in ste]
            s2.append(c)
            r2 = addn(intv, strv, bts, s2, mnum)
            for rr in r2:
                retv.append(rr)
            continue
        if "oct" == c:
            strv = oct(intvo)[2:]
            intv = int(strv)
            if intv > 9999:
                continue
            s2 = [s for s in ste]
            s2.append(c)
            r2 = addn(intv, strv, bts, s2, mnum)
            for rr in r2:
                retv.append(rr)
            continue
        if "bksp" == c:
            strv = strvo[:-1]
            if strv == "":
                strv = "0"
            intv = int(strv)
            if intv > 9999:
                continue
            s2 = [s for s in ste]
            s2.append(c)
            r2 = addn(intv, strv, bts, s2, mnum)
            for rr in r2:
                retv.append(rr)
            continue
        if strvo == "0":
            strv = c
        else:
            strv = strvo + c
        intv = int(strv)
        s2 = [s for s in ste]
        if intv > 9999:
            continue
        s2.append(c)
        r2 = addn(intv, strv, bts, s2, mnum)
        for rr in r2:
            retv.append(rr)
        continue
    return retv

so = set()
lo = 0
for k in range(20):
    vvs = addn(0, "0", btsa, [], k)
    so = so.union(set([v[0] for v in vvs]))
    vs = sorted(list(so))
    if sum(vs) and sum(vs) == lo:
        print(sum(vs))
        break
    lo = sum(vs)