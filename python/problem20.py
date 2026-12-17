list=list(map(int,input().split()))
freq={}
for ele in list:
    if ele in freq:
        freq[ele]+=1
    else:
        freq[ele]=1

for ele in freq:
    print(ele," : ",freq[ele])