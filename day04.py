with open("data/input04.txt") as f:
    L=[x.strip() for x in f.readlines()]

def kPeriodic(code,k):
    for i in range(k):
        E=set(code[j] for j in range(i,len(code),k))
        if(len(E)>2) or (len(E)==2 and "?" not in E):
            return False
    return True

def period(code):
    k=1
    while not(kPeriodic(code,k)):k+=1
    return k

part1=sum(period(c) for c in L)
part2=period("".join(L))
print(part1)
print(part2)