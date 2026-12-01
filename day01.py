from collections import Counter
with open("data/input01.txt") as f:
    L=[int(x) for x in f.readlines()]
e=Counter(L).most_common()
part1=e[0][0]*e[1][0]*e[2][0]
part2=e[-1][0]*e[-2][0]*e[-3][0]
print(part1)
print(part2)