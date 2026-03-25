n = int(input())
Length = list(map(int, input().split()))
Speed = list(map(int, input().split()))
result = []
# def min(a,b):
#     return a/b

# for i in range(n):
#     result.append(min(Length[i], Speed[i]))
# print(int(max(result)))
max_time = 0
left = 0
right = n-1
while left<= right:
    time_left = Length[left]/Speed[left]
    time_right = Length[right]/Speed[right]
    left+=1
    right-=1
    max_time = max(max_time, time_left, time_right)
print(int(max_time))