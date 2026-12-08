from math import sqrt,ceil
with open("data/input08.txt") as f:
    L=[x.split()[-1] for x in f.readlines()]
    L[1],L[2]=int(L[1]),int(L[2])

def fastroot(k,offset):
    k-=offset
    if k<0:k=1
    return ceil((1+sqrt(1+8*k))/2)-1

def tri(i,offset):
    return offset+i*(i+1)//2

def f(seed,i):
    n=len(seed)
    if i<=n:
        return seed[i-1]
    r=fastroot(i,n)
    return f(seed,tri(r+1,n)-i-1)        

seed=L[0]
inc=100000000000000
part1="".join(f(seed,i) for i in range(L[1],L[1]+L[2]))
part2="".join(f(seed,i) for i in range(L[1]+inc,L[1]+inc+L[2]))
print(part1)
print(part2)