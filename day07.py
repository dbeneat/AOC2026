import numpy as np
import sympy as sp

vars=set()
rules=[]
with open("data/input07.txt") as f:
    for line in f:
        line=line.split()
        n=len(line)
        vars.add(line[0])
        if n==4:
            p=line[3].split(",")
            rules.append((line[0],"at",int(p[0]),int(p[1])))
        if n==5:
            ref=line[4]
            p=line[2].split(",")
            rules.append((line[0],"add",ref,int(p[0]),int(p[1])))
            vars.add(ref)
        if n==6:
            rules.append((line[0],"mid",line[3],line[5]))
            vars.add(line[3])
            vars.add(line[5])

vars=list(vars)+["constX","constY"]
ind={}
for i in range(len(vars)):
    ind[vars[i]]=i 
M=[]
for r in rules:
    eq=[0]*len(vars)
    if r[1]=="at":
        eq[ind[r[0]]]=-1
        eq[ind["constX"]],eq[ind["constY"]]=r[2],r[3]
    if r[1]=="add":
        eq[ind[r[0]]]=-1
        eq[ind[r[2]]],eq[ind["constX"]],eq[ind["constY"]]=1,r[3],r[4]
    if r[1]=="mid":
        eq[ind[r[0]]]=-2
        eq[ind[r[2]]],eq[ind[r[3]]]=1,1
    M.append(eq)
M=sp.Matrix(M) 
M,perm=M.rref()
u=M[perm.index(ind["SHOVEL"]),-2:]
v=M[perm.index(ind["X"]),-2:]
part1=f"{-u[0]},{-u[1]}"
part2=f"{-v[0]},{-v[1]}"
print(part1)
print(part2)