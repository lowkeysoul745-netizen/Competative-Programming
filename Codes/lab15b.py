a = "ABABDABACDABABCABAB"
b = "ABABCABAB"
n = len(a)
m = len(b)
y = 0
for i in range(n-m +1):
    if a[i:i+m] == b :
        print("Found")
        print(i)