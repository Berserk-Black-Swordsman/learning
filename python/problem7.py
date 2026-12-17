n=input()
freq={}
for ele in n:
    if ele in freq:
        freq[ele]+=1
    else:
        freq[ele]=1
for ch in freq:
    print(f"{ch} : {freq[ch]}")