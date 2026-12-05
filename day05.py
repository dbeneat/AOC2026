with open("data/input05.txt") as f:
    L=f.read().split()

def interpret(start,x):
    s=start
    x=x[1:-1]
    if x.isdigit():
        if s=="0":news=x
        else:news=s+x
    elif x[0]=="*":news=str(int(s)*int(x[1:]))
    elif x[0]=="/":news=str(int(s)//int(x[1:]))
    elif x[1:3]=="->":news=s.replace(x[0],x[3])
    elif x=="oct":news=str(oct(int(s)))[2:]
    elif x=="bksp":
        if len(s)>1:news=s[:-1]
        else:news="0"
    if len(news)<=4:return news
    else:return s

N=set("0")
iter=0
while True:
    iter+=1
    newN=set()
    for s in N:
        for x in L:newN.add(interpret(s,x))
    if iter==3:part1=sum(int(n) for n in newN)
    if len(newN)==len(N):part2=sum(int(n) for n in newN);break
    N=newN
print(part1)
print(part2)