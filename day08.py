with open("data/input08.txt") as f:
    L=[x.split()[-1] for x in f.readlines()]
    L[1],L[2]=int(L[1]),int(L[2])


def root(k,offset):
    n=0
    while offset+n*(n+1)//2<k:
        n+=1
    return n

def tri(i,offset):
    return offset+i*(i+1)//2

#n=5
#for i in range(1,15):
#    r=root(i,n)
#    s=tri(r,n)-tri(r-1,n)
#    print(i,"->",r,s,tri(r+1,n)-i-1)

def f(seed,i):
    n=len(seed)
    if i<=n:
        return seed[i-1]
    r=root(i,n)
    s=tri(r,n)-tri(r-1,n)
    return f(seed,tri(r+1,n)-i-1)        

seed=L[0]
inc=100000000000000
part1="".join(f(seed,i) for i in range(L[1],L[1]+L[2]))
part2="".join(f(seed,i) for i in range(L[1]+inc,L[1]+inc+L[2]))
print(part1)
print(part2)