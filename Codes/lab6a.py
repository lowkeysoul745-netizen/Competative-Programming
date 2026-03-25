# find the uinuq number (using XOR )
n = int(input("Enter the number of elements: "))
arr = list(map(int, input("Enter the elements: ").split()))
unique_number = 0
for num in arr:
    unique_number ^= num
print("The unique number is:", unique_number)