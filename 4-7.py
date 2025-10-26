scores=input().split()
a,b,c=map(int, scores)
if a>=b and a>=c:
    best=a
elif b>=a and b>=c:
    best=b
else:
    best=c
print(best)
