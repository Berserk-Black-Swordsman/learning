n=input()
vow="aeiouAEIOU"
vow_count=0
conc_count=0
for ch in n:
    if ch in vow:
        vow_count+=1
    elif ch.isalpha():
        conc_count+=1
print("vowels:",vow_count)
print("consonants:",conc_count)