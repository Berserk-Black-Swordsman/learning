li=list(map(int,input().split()))
rev=[]
for i in range(len(li)-1,-1,-1):
    rev.append(li[i])
print(rev)