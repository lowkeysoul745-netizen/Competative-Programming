n = int(input("No of Students : "))
lst = list(map(int, input("Enter marks: ").split()))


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

final = divide(lst)
print(final)

