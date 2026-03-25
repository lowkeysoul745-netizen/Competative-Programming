n = int(input())
lst = list(map(int, input().split()))
result = []
# for i in range(n//2):
#     result.append(lst[i])
#     result.append(lst[n-1-i])

# print(result)

left = 0
right = n-1

while left<= right:
    if left == right:
        print(lst[left], end = " ")
    else:
        print(lst[left], lst[right], end = " ")
    left+=1
    right-=1

