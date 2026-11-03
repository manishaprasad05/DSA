
# Linear Search

arr = [5, 50, 60, 70, 80, 6, 8, 7, 1, 9, 2, 66, 77]
key = int(input("Enter value for search => "))

def linear_search(arr, key):
    for i in range(len(arr)):  
        if arr[i] == key:
            return i
    return -1

result = linear_search(arr, key)

if result != -1:
    print("Value Found At", result, "Index")
else:
    print("Value Not Found!")
