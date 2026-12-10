with open("data/input10.txt") as f:
    L=[[list(y) for y in x.split("\n") ]for x in f.read().split("\n\n")]

for region in L:
    for i,line in enumerate(region):
        for j,x in enumerate(line):
            if region[i][j]==".":
                region[i][j]=1
def solve(region):
    R=set()
    S=set()
    for i,line in enumerate(region):
        for j,x in enumerate(line):
            if x=="S":R.add((i,j,""))
            if x=="@":S.add((i,j))
    Q=R.copy()
    Obj=S.copy()
    seen=R.copy()
    res=0
    steps=0
    while len(Obj):
        steps+=1
        newQ=set()
        for (i,j,instr) in Q:
            for (ni,nj,dir) in [(i-1,j,"U"),(i+1,j,"D"),(i,j-1,"L"),(i,j+1,"R")]:
                if region[ni][nj]!="#" and (ni,nj) not in seen:
                    if region[ni][nj]==".":region[ni][nj]=steps
                    newQ.add((ni,nj,instr+dir))
                    seen.add((ni,nj))
                    if (ni,nj) in Obj:
                        Obj.remove((ni,nj))
                        res+=len(instr+dir)
        Q=newQ
    return res

def score(gr,reg):
    s=1
    for (i,j) in gr:
        if reg[i][j]=="@":
            s+=100
        elif reg[i][j]=="S":
            s-=100    
        else:
            s+=reg[i][j]
    return s


def solve2(region):
    R=set()
    S=set()
    for i,line in enumerate(region):
        for j,x in enumerate(line):
            if x=="@":R.add((i,j))
            if x=="S":S.add((i,j))
    R=tuple(R)
    Q={R}
    Obj=S.copy()
    seen=set(R)
    res=0
    while True:
        res+=1
        newQ=set()
        for group in Q:
            for (di,dj) in [(-1,0),(1,0),(0,-1),(0,1)]:
                ngroup=tuple((i+di,j+dj) if region[i+di][j+dj]!="#" else (i,j) for (i,j) in group)
                if ngroup not in seen:
                    newQ.add(ngroup)
                    seen.add(ngroup)
                    if all((ni,nj) in Obj for (ni,nj) in ngroup):
                        return res
        if len(newQ)>100000:
            M=list(newQ)
            M.sort(key=lambda gr:score(gr,region))
            M=M[:100000]
            newQ=set(M)
        Q=newQ

part1,part2=1,1
for i,r in enumerate(L):
    part1*=solve(r)
    part2*=solve2(r)
print(part1)
print(part2)