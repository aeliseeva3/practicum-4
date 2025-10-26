score=input()
a,b=map(int, score.split(':'))
if a>b:
    print(1)
elif b>a:
    print(2)
else:
    print(0)
