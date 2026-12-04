fl = open("./day4/day4_part1_google.txt", "r", encoding = "UTF-8")
ll = fl.readlines()
l2j = [("").join([l.strip() for l in ll])]
fl.close()
for la in [ll, l2j]:
    sm = 0
    for l in la:
        l2 = l.strip()
        for ix in range(1, len(l2) + 1):
            l0 = l2[:ix]
            l3 = (l0 * ((len(l2) + ix * (len(l2) % ix) - len(l2) % ix) // ix))[:len(l2)]
            cor = True
            for ix2 in range(len(l2)):
                for ix3 in range(ix2 + ix, len(l2), ix):
                    if l2[ix2] != "?" and l2[ix3] != "?" and l2[ix2] != l2[ix3]:
                        cor = False
                        break
                if not cor:
                    break
            if not cor:
                continue
            for ix2 in range(len(l2)):
                if l2[ix2] != "?" and l3[ix2] != "?" and l2[ix2] != l3[ix2]:
                    cor = False
                    break
            if cor:
                #print(ix, l2, l3, l0)
                sm += ix
                break
    print(sm)