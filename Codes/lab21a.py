from collections import defaultdict

n = int(input())
tree = defaultdict(list)
file_index = {}

for _ in range(n):
    directory, file = input().split()
    tree[directory].append(file)
    file_index[file] = True

search_file = input()

print("File System Structure")
for directory in tree:
    print(directory, "->", *tree[directory])

print("\nSearch Result")
if search_file in file_index:
    print("File Found")
else:
    print("File Not Found")



# Input :
# 3
# docs report.txt
# docs notes.txt
# images photo.jpg
# report.txt

# Output:
# File System Structure
# docs -> report.txt notes.txt
# images -> photo.jpg

# Search Result
# File Found