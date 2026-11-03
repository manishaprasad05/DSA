
# Binary Search
arr= [10,20,30,40,50,60,70,80]
key = int(input("Enter value for search => "))

def binary_search(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            low = mid + 1
        else:
            high = mid - 1
    return -1

result = binary_search(arr, key)

if result != -1:
    print("Value Found At", result, "Index")
else:
    print("Value Not Found!")
