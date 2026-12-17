li=list(map(int,input().split()))
highest=li[0]
s_high=li[0]
for ele in li:
    if ele>highest:
        highest=ele
    elif ele>s_high:
        s_high=ele
print(highest)
print(s_high)