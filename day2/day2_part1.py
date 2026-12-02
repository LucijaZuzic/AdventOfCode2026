fl = open("./day2/day2_part1_google.txt", "r", encoding = "UTF-8")
ll = fl.readlines()
fl.close()
seqe = "roygbv"
for l2 in ll:
    l = l2.strip()
    cpos = 0
    nix = []
    oo = 0
    for ix in range(len(l)):
        npos = seqe.index(l[ix])
        if npos <= cpos:
            oo += 1
        nix.append(oo * len(seqe) + npos)
        cpos = npos
    print(nix[-1])