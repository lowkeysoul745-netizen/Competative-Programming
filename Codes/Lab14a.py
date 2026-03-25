a = input()
b = input()
# if b in a:
#     print("Pattern Found")
# else:
#     print("Pattern not found")
n = a.length
m = b.length
for i in range(n-m+1):
    j = 0
    while j<m and a[i+j] == b[j]:
        j+=1
    if j==m:
        found =True
        break
if found:
    print("Pattern Found")
else:
    print("Not found")