s=input()
upper=""
lower=""
for ch in s:
    #upper
    if "a"<=ch<="z":
        upper+=chr(ord(ch)-32)
    else:
        upper+=ch
    #lower
    if "A"<=ch<="Z":
        lower+=chr(ord(ch)+32)
    else:
        lower+=ch
print("upper case: ",upper)
print("lower case: ",lower)