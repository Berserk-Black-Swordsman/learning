arr=list(map(int,input().split()))
e_count=0
o_count=0
for ele in arr:
    if ele%2==0:
        e_count+=1
    else:
        o_count+=1
print("even count: ",e_count)
print("odd count: ",o_count)