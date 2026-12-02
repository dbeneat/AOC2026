s="roygbvroygbv"
costs={}
for i in range(6):
    for j in range(i+1,i+7):
        x=s[i]+s[j]
        if x not in costs:
            costs[x]=j-i

with open("data/input02.txt") as f:
    prog="r"+f.read().strip()
ideal="rvbgyo"
part1=sum(costs[prog[i:i+2]] for i in range(len(prog)-1))
prog="".join(sorted(list(prog),key=lambda c:ideal.index(c)))
part2=sum(costs[prog[i:i+2]] for i in range(len(prog)-1))
print(part1)
print(part2)