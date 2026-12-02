fl = open("./day1/day1_part1_google.txt", "r", encoding = "UTF-8")
ll = fl.readlines()
fl.close()
nms = [int(x.strip()) for x in ll]
snms = set(nms)
cnms = {c: nms.count(c) for c in snms}
csnms = sorted([(cnms[c], c) for c in snms], reverse = True)
print(csnms[0][1] * csnms[1][1] * csnms[2][1])