n=input()
result=""
for ele in n:
    if "a"<=ele<="z":
        result+=chr(ord(ele)-32)
    elif "A"<=ele<="Z":
        result+=chr(ord(ele)+32)
    else:
        result+=ele
print(result)