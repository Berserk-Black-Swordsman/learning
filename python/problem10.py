n=input()
fre1={}
lis=[]
for ch in n:
    if ch in fre1:
        fre1[ch]+=1
    else:
        fre1[ch]=1

for ch in n:
    if fre1[ch]==1:
        print("non repeated 1st ch: ",ch)
        break
else:
    print("not found")