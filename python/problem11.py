word=input()
ch=input()
ch_replace=input()
result=""
for ele in word:
    if ele==ch:
        result+=ch_replace
    else:
        result+=ele
print(result)