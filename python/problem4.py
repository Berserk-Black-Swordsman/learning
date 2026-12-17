n=input()
reverse=""
for i in range(len(n)-1,-1,-1):
    reverse+=n[i]
print(reverse)