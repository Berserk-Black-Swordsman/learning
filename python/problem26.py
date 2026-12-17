n=int(input())
k=[]
while n>0:
    dig=n%10
    k.append(dig)
    n//=10
k.sort()
print("min: ","".join(map(str,k)))
k.sort(reverse=True)
print("max: ","".join(map(str,k)))