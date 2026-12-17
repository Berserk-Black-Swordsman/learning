def isprime(n):
    if n<=1:
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False
    return True

n=int(input())
count=0
for i in range(1,n+1):
    if isprime(i):
        print(i,end=" ")
        count+=1
print(f"\ntotal: {count}")