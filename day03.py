T={}
with open("data/input03.txt") as f:
    for i,s in enumerate(f):
        for j,x in enumerate(s):
            if x=="#": T[(i,j)]=True
part1,skewed=0,0
for (i1,j1) in T:
    for (i2,j2) in T:
        di,dj=i2-i1,j2-j1
        i3,j3=i2+dj,j2-di
        i4,j4=i1+dj,j1-di
        if (i3,j3) in T and (i4,j4) in T:
                if di>0 and di*dj==0:
                    part1+=1
                if di>0 and dj>0:
                    skewed+=1
part2=part1+skewed
print(part1)
print(part2)