# a = "ABABCABAB"
# n = len(a)
# count = 0
# left = 0
# right = n//2 + 1
# for i in range(n//2):
#     if a[left] == a[right]:
#         count+=1
#         left+=1
#         right+=1
#     else:
#         break
# print(count)


a = "ABABCABAB"
n = len(a)
count = 0
lps = [0]*n
i = 1
while i < n:
    if a[i] == a[count]:
        count +=1
        lps[i] = count
        i+=1
    else:
        if count != 0:
            count = lps[count-1]
        else:
            lps[i] = 0
            i+=1
print(lps[-1])