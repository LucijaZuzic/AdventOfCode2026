fl = open("./day2/day2_part1_google.txt", "r", encoding = "UTF-8")
ll = fl.readlines()
fl.close()
seqe = "roygbv"

def combo(lete, ncombo):
    if len(ncombo) == len(lete):
        return [ncombo]
    combos = []
    for le in lete:
        if le not in ncombo:
            combos2 = combo(lete, ncombo + le)
            for c2 in combos2:
                combos.append(c2)
    return combos

ac = combo(seqe, "")
for l2 in ll:
    l = l2.strip()
    lcnt = {c: l2.count(c) for c in seqe}
    maxis = ""
    maxic = 0
    for aa in ac:
        l3 = ""
        for a in aa:
            l3 += a * lcnt[a]
        cpos = 0
        nix = []
        oo = 0
        for ix in range(len(l3)):
            npos = seqe.index(l3[ix])
            if npos <= cpos:
                oo += 1
            nix.append(oo * len(seqe) + npos)
            cpos = npos
        cscr = nix[-1]
        if cscr > maxic:
            maxis = l3
            maxic = cscr
    print(maxic)