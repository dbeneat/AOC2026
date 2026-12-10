with open("data/test09.txt") as f:
    L=f.readlines()
    L=[list(x.strip()) for x in L]

def get(i,j):
    n,p=len(L),len(L[0])
    if i<0 or i>=n or j<0 or j>=p:
        return "#"
    return L[i][j]

neigh={}
for i,line in enumerate(L):
    for j,x in enumerate(line):
        c=L[i][j]
        if c=="#":neigh[(i,j)]=set()
        if c==".":neigh[(i,j)]={(i-1,j),(i+1,j),(i,j-1),(i,j+1)}
        if c=="F":neigh[(i,j)]={(i+1,j),(i,j+1)}
        if c=="7":neigh[(i,j)]={(i,j-1),(i+1,j)}
        if c=="L":neigh[(i,j)]={(i-1,j),(i,j+1)}
        if c=="J":neigh[(i,j)]={(i,j-1),(i-1,j)}
        if c=="-":neigh[(i,j)]={(i,j-1),(i,j+1)}
        if c=="|":neigh[(i,j)]={(i-1,j),(i+1,j)}

def deduce():
    while True:
        changed=False
        for i,line in enumerate(L):
            for j,x in enumerate(line):
                if L[i][j] not in [".","#"]:continue
                N=list(neigh[(i,j)])
                for u in N:
                    if (i,j) not in neigh.get(u,set()):
                        neigh[(i,j)].discard(u)
                        print("...remove",i,j)
                        changed=True
                F=set()
                for p in neigh[(i,j)]:
                    if len(neigh.get(p,set()))==2:F.add(p)
                if len(F)==2:
                    neigh[(i,j)]=F
                N=neigh[(i,j)]
                if len(neigh[(i,j)])==2:
                    if N=={(i+1,j),(i,j+1)}:L[i][j]="F"
                    if N=={(i,j-1),(i+1,j)}:L[i][j]="7"
                    if N=={(i-1,j),(i,j+1)}:L[i][j]="L"
                    if N=={(i,j-1),(i-1,j)}:L[i][j]="J"
                    if N=={(i,j-1),(i,j+1)}:L[i][j]="-"
                    if N=={(i-1,j),(i+1,j)}:L[i][j]="|"
                    changed=True
        print(neigh[(0,0)])
        for line in L:
            print(line)
        print()
        if not changed:break

T={".":0,"#":0,"|":2,"-":3,"F":5,"7":7,"L":11,"J":13}
def cost():
    c=0
    for i,line in enumerate(L):
        for j,x in enumerate(line): 
            c+=T[L[i][j]]*(1+i+1000*j)
    return c

deduce()
for i,line in enumerate(L):
    print([(c,len(neigh[(i,j)])) for j,c in enumerate(line)])
print(cost())