lst = [100,200,600,400,457,389,567,896,245,1000,900]
max = lst[0]
for i in range(len(lst)):
    if lst[i]>= max:
        max= lst[i]
print(max)