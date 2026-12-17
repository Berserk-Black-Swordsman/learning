n=input()
m=input()

freq1={}
freq2={}

for ch in n:
    if ch in freq1:
        freq1[ch]+=1
    else:
        freq1[ch]=1

for ch in m:
    if ch in freq2:
        freq2[ch]+=1
    else:
        freq2[ch]=1

if freq1==freq2:
    print("anagram")
else:
    print("not anagram")
