n = int(input())

books = {}
for i in range(n):
    book, id = input().split()
    books[id] = book

m = int(input())
for i in range(m):
    s = input().strip()
    found = False
    for key, value in books.items():
        if value == s:
            print(key)   
            found = True
            break
    if not found:
        print("Notfound")