#Quick sort

def quick(arr):
    if len(arr)<=1:
        return arr
    pivot=arr[-1]
    smaller=[x for x in arr[:-1] if x <= pivot]
    bigger=[x for x in arr[:-1] if x > pivot]

    return quick(smaller)+[pivot]+quick(bigger)
print(quick([5,3,8,1,4]))
