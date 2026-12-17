l=list(map(int,input().split()))
k=int(input())
result=''
for ele in l:
    if ele==k:
        result="element found"
    else:
        result="element not found...!"
print(result)