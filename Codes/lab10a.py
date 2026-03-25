n = int(input())
table = set()
for _ in range(n):
    table.add(input().strip())
m = int(input())
for _ in range(m):
    s = input().strip()
    if s in table:
        print("Found")
    else:
        print("Notfound")