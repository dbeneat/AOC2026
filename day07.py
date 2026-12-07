
T={}
with open("data/input07.txt") as f:
    for line in f:
        line=line.split()
        n=len(line)
        if n==4:
            p=line[3].split(",")
            T[line[0]]=("at",int(p[0]),int(p[1]))
        if n==5:
            ref=line[4]
            p=line[2].split(",")
            T[line[0]]=("add",ref,int(p[0]),int(p[1]))
        if n==6:
            T[line[0]]=("mid",line[3],line[5])



       
def ev(s,T):
    u=T[s]
    if u[0]=="at":return u[1],u[2]
    if u[0]=="add":
        x1,y1=ev(u[1],T)
        x2,y2=u[2],u[3]
        T[s]=("at",x1+x2,y1+y2)
        return x1+x2,y1+y2
    if u[0]=="mid":
        x1,y1=ev(u[1],T)
        x2,y2=ev(u[2],T)
        T[s]=("at",(x1+x2)//2,(y1+y2)//2)
        return (x1+x2)//2,(y1+y2)//2
    if u[0]=="opposite":
        x1,y1=ev(u[1],T)
        x2,y2=ev(u[2],T)
        T[s]=("at",2*x1-x2,2*y1-y2)
        return 2*x1-x2,2*y1-y2

x1,y1=ev("SHOVEL",T)
part1=f"{x1},{y1}"
print(part1)

