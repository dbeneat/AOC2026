with open("data/input09.txt") as f:
    L=f.readlines()
    L=[list(x.strip()) for x in L]

def get(i,j):
    n,p=len(L),len(L[0])
    if i<0 or i>=n or j<0 or j>=p:
        return "#"
    return L[i][j]


def connU(i,j):return get(i-1,j) in ["7","|","F"]
def connD(i,j):return get(i+1,j) in ["J","|","L"]
def connL(i,j):return get(i,j-1) in ["L","-","F"]
def connR(i,j):return get(i,j+1) in ["J","-","7"]
def obsU(i,j):return get(i-1,j) in ["J","-","L","#"]
def obsD(i,j):return get(i+1,j) in ["7","-","F","#"]
def obsL(i,j):return get(i,j-1) in ["J","|","7","#"]
def obsR(i,j):return get(i,j+1) in ["L","|","F","#"]


def deduce():
    while True:
        changed=False
        for i,line in enumerate(L):
            for j,x in enumerate(line):
                if x!=".":continue
                u,d,l,r=connU(i,j),connD(i,j),connL(i,j),connR(i,j)
                if (u,d,l,r)==(0,1,0,1):L[i][j]="F";changed=True
                if (u,d,l,r)==(0,1,1,0):L[i][j]="7";changed=True
                if (u,d,l,r)==(1,0,0,1):L[i][j]="L";changed=True
                if (u,d,l,r)==(1,0,1,0):L[i][j]="J";changed=True
                if (u,d,l,r)==(0,0,1,1):L[i][j]="-";changed=True
                if (u,d,l,r)==(1,1,0,0):L[i][j]="|";changed=True
                u,d,l,r=obsU(i,j),obsD(i,j),obsL(i,j),obsR(i,j)
                if (u,d,l,r)==(0,1,0,1):L[i][j]="J";changed=True
                if (u,d,l,r)==(0,1,1,0):L[i][j]="L";changed=True
                if (u,d,l,r)==(1,0,0,1):L[i][j]="7";changed=True
                if (u,d,l,r)==(1,0,1,0):L[i][j]="F";changed=True
                if (u,d,l,r)==(0,0,1,1):L[i][j]="|";changed=True
                if (u,d,l,r)==(1,1,0,0):L[i][j]="-";changed=True
        if not changed:break

T={".":0,"#":0,"|":2,"-":3,"F":5,"7":7,"L":11,"J":13}
def cost():
    c=0
    for i,line in enumerate(L):
        for j,x in enumerate(line): 
            c+=T[L[i][j]]*(1+i+1000*j)
    return c

deduce()
for line in L:
    print(line)
print(cost())