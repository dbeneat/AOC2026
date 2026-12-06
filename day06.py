from collections import defaultdict
T=defaultdict(list)
with open("data/input06.txt") as f:
    for x in f:
        a,b=x.split("-")
        a,L=int(a),[int(c) for c in b.split(",")]
        T[a].extend(L)
        for c in L:
            T[c].append(a)

def corners(T):
    C=[]
    for x in T:
        if len(T[x])==2:C.append(x)
    return C

def BFSstep(A,seen):
    newA=set()
    for a in A:
        for x in T[a]:
            if x not in seen:
                newA.add(x)
                seen.add(x)
    return newA

[a,b,c,d]=corners(T)
A1,A2,A3,A4={a},{b},{c},{d}
seen1,seen2,seen3,seen4={a},{b},{c},{d}
while True:
    A1=BFSstep(A1,seen1)
    A2=BFSstep(A2,seen2)
    A3=BFSstep(A3,seen3)
    A4=BFSstep(A4,seen4)
    i=A1.intersection(A2,A3,A4)
    if i:
        part1=list(i)[0]
        break
print(part1)

#If A,B,C have coords (47,30),(29,59),(56,35)
#and if M(x,y) is at L1-distance d1,d2,d3 from A,B,C then,
#abs(x-47)+abs(y-30)=d1
#abs(x-29)+abs(y-59)=d2
#abs(x-56)+abs(y-35)=d3
#(for lack of a better idea, we can bruteforce the solution)
#The solution is not unique, so the first step is to find
#a fourth anchor point D whose coords are uniquely determined from its
#L1-distances to A,B,C.
def L1dist(src,dst):
    d=0
    A,seen={src},{src}
    while dst not in A:
        A=BFSstep(A,seen)
        d+=1
    return d

def bruteforce(coords,dists):
    candidates=[]
    for x in range(1000):
        for y in range(1000):
            if all(abs(x-p[0])+abs(y-p[1])==d for p,d in zip(coords,dists)):
                candidates.append((x,y))
    return candidates

def unique(T,inds,coords):
    for ind in T:
        d=[L1dist(ind,p) for p in pts]
        candidates=bruteforce(coords,d)
        if len(candidates)==1:
            return ind,candidates[0]         

pts=[1,2,3]
d1=L1dist(2026,1)
d2=L1dist(2026,2)
d3=L1dist(2026,3)
coords=[(47,30),(29,59),(56,35)]
dists=[d1,d2,d3]
pt4,coord4=unique(T,pts,coords)
pts.append(pt4)
coords.append(coord4)
d4=L1dist(2026,pt4)

p=bruteforce(coords,[d1,d2,d3,d4])[0]
part2=str(p[0])+"-"+str(p[1])
print(part2)