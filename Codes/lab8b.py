n = int(input("No of Runners : "))
runners = []
for i in range(n):
    time, id = map(int, input().split())
    runners.append((time,id))


def divide(arr):
    if len(arr)<=1:
        return arr
    mid = len(arr)//2
    a= divide(arr[:mid])
    b = divide(arr[mid:])
    return merge(a,b)

def merge(a, b):
    merged = []
    i = j = 0
    while(i<len(a) and j<len(b)):
        if a[i] < b[j]:
            merged.append(a[i])
            i+=1
        else:
            merged.append(b[j])
            j+=1
    merged.extend(a[i:])
    merged.extend(b[j:])
    
    return merged

final = divide(runners)
print("answer")
for i in range(10):
    print(final[i][0], final[i][1])

