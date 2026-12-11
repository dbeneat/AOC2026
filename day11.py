with open("data/input11.txt") as f:
    L=[x.strip() for x in f.readlines()]

def f(acc):
    for line in L:
        x=line.split()
        if len(x)==9:
            a,b=x[-2],x[-1]
            if a=="<" and acc>=int(b):continue
            if a==">" and acc<=int(b):continue
        a,b=x[2],x[4]
        if a=="acc":acc+=int(b)
        if b=="acc":acc=int(a)-acc
    return acc

def inverse(n):
    S={n}
    for k,line in enumerate(reversed(L)):
        print(k)
        newS=set()
        for n in S:
            x=line.split()
            cond=False
            if len(x)==9:cond,c,d=True,x[-2],x[-1]
            a,b=x[2],x[4]
            if a=="acc":prevn=n-int(b)
            if b=="acc":prevn=int(a)-n
            if cond:
                if c=="<":
                    if prevn<int(d):newS.add(prevn)
                    if n>=int(d):newS.add(n)
                if c==">":
                    if prevn>int(d):newS.add(prevn)
                    if n<=int(d):newS.add(n)
            else:
                newS.add(prevn)
        S=newS
        print(len(S))
    return S

part1=f(2026)
#part2=len(inverse(2026))

print(part1)
#print(part2)