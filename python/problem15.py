arr=list(map(int,input().split()))
minimum=arr[0]
maximum=arr[0]
for ele in arr:
    if ele<=minimum:
        minimum=ele
    if ele>=maximum:
        maximum=ele
print("minimum: ",minimum)
print("maximum: ",maximum)