fl = open("./day8/day8_part1_google.txt", "r", encoding = "UTF-8")
ll = fl.readlines()
fl.close()

pwd, sv, lv = [ll[ix].strip().split(": ")[1] for ix in range(3)]
sv, lv = 100000000000000 + int(sv), int(lv)
ans = ""
for k in range(sv, sv + lv):
    while k > len(pwd):
        offset = k - len(pwd)
        step = round((2 * offset) ** 0.5)
        k = step * (step + 3) // 2 - offset
    ans += pwd[k - 1]
print(ans)