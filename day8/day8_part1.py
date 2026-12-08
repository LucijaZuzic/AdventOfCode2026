fl = open("./day8/day8_part1_google.txt", "r", encoding = "UTF-8")
ll = fl.readlines()
fl.close()

pwd, sv, lv = [ll[ix].strip().split(": ")[1] for ix in range(3)]
sv, lv = int(sv), int(lv)
pwdn = pwd
n = 0
while len(pwdn) < sv + lv: 
    ad = ""
    for ii in range(n - 1, -1, -1):
        npos = (n - 1 + ii) % len(pwdn)
        ad += pwdn[npos]
    pwdn += ad
    n += 1
print(pwdn[sv - 1:sv - 1 + lv])