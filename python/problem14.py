l=list(map(int,input().split()))
total=0
for ele in l:
    total+=ele
#count length
count=0
for e in l:
    count+=1
print("sum: ",total)
print("average: ",total/count)  