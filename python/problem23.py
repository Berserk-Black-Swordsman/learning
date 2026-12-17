n=int(input())
while n>=10:
    total=0
    while n>0:
        dig=n%10
        total+=dig
        n//=10
    n=total
print(n)